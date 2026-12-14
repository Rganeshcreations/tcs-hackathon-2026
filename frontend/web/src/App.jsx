import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  Activity, AlertCircle, ArrowDownRight, ArrowRight, ArrowUpRight, Bell,
  Box, CalendarDays, Check, ChevronDown, ChevronLeft, ChevronRight,
  CircleHelp, CreditCard, Download, LayoutDashboard, LifeBuoy, LoaderCircle,
  Menu, MoreHorizontal, PackageCheck, RefreshCw, Search, Settings,
  ShieldCheck, ShoppingBag, ShoppingCart, SlidersHorizontal, Upload,
  Users, X
} from "lucide-react";
import {
  Area, AreaChart, Bar, BarChart, CartesianGrid, Cell, Legend, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis
} from "recharts";
import { api } from "./api";
import StorefrontHome from "./StorefrontHome";

const navGroups = [
  { label: "WORKSPACE", items: [
    { name: "Overview", icon: LayoutDashboard },
    { name: "Customer journeys", icon: Activity },
    { name: "Friction queue", icon: AlertCircle },
  ]},
  { label: "CUSTOMERS", items: [
    { name: "Customer directory", icon: Users },
    { name: "Orders & delivery", icon: PackageCheck },
    { name: "Payments", icon: CreditCard },
  ]},
  { label: "MANAGE", items: [
    { name: "Reports", icon: CalendarDays },
    { name: "Settings", icon: Settings },
  ]},
];

function Metric({ label, value, icon: Icon, note }) {
  return <article className="metric-card">
    <div className="metric-top"><span>{label}</span><span className="metric-icon"><Icon size={17}/></span></div>
    <div className="metric-value">{value}</div>
    <div className="metric-bottom"><span className="metric-note">{note}</span></div>
  </article>;
}

function Status({ value }) {
  const label = value === "proposed" ? "Open" : value === "in_progress" ? "In progress" : value === "resolved" ? "Resolved" : value;
  return <span className={`status status-${label.toLowerCase().replaceAll(" ", "-")}`}><i/>{label}</span>;
}

function App() {
  const [showHome, setShowHome] = useState(true);
  const [active, setActive] = useState("Overview");
  const [summary, setSummary] = useState(null);
  const [findings, setFindings] = useState([]);
  const [customers, setCustomers] = useState([]);
  const [orders, setOrders] = useState([]);
  const [payments, setPayments] = useState([]);
  const [query, setQuery] = useState("");
  const [priority, setPriority] = useState("All priorities");
  const [mobileOpen, setMobileOpen] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [working, setWorking] = useState(false);
  const fileRef = useRef(null);

  const loadData = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const [s, f, c, o, p] = await Promise.all([
        api.summary(), api.findings({ limit: 250 }), api.customers("",), api.orders(), api.payments()
      ]);
      setSummary(s);
      setFindings(f.findings || []);
      setCustomers(c.customers || []);
      setOrders(o.orders || []);
      setPayments(p.payments || []);
    } catch (err) {
      setError(err.message || "Unable to connect to the operations service.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (!showHome) loadData();
  }, [loadData, showHome]);

  const showNotice = (message) => {
    setNotice(message);
    window.setTimeout(() => setNotice(""), 3500);
  };

  const runSample = async () => {
    setWorking(true); setError("");
    try {
      const result = await api.analyzeSample();
      await loadData();
      showNotice(`Sample processed: ${result.validation.rows_accepted} events accepted; ${result.persisted_findings} new cases stored. Synthetic data.`);
    } catch (err) { setError(err.message); }
    finally { setWorking(false); }
  };

  const uploadFile = async (event) => {
    const file = event.target.files?.[0];
    if (!file) return;
    setWorking(true); setError("");
    try {
      const result = await api.upload(file);
      await loadData();
      showNotice(`Upload complete: ${result.validation.rows_accepted} events accepted; ${result.persisted_findings} new cases stored.`);
    } catch (err) { setError(err.message); }
    finally { setWorking(false); event.target.value = ""; }
  };

  const updateStatus = async (item, status) => {
    setWorking(true); setError("");
    try {
      await api.updateFinding(item.id, status);
      await loadData();
      showNotice(`${item.case_id} updated to ${status.replace("_", " ")}.`);
    } catch (err) { setError(err.message); }
    finally { setWorking(false); }
  };

  const filteredFindings = useMemo(() => findings.filter(item => {
    const matchesText = [item.case_id, item.customer_id, item.session_id, item.issue, item.stage].join(" ").toLowerCase().includes(query.toLowerCase());
    const matchesPriority = priority === "All priorities" || item.priority === priority;
    return matchesText && matchesPriority;
  }), [findings, query, priority]);

  const title = active === "Overview" ? "Overview" : active;
  const statusChart = ["proposed","in_progress","resolved","dismissed"].map(status => ({ name: status.replace("_"," "), value: findings.filter(item => item.status === status).length })).filter(item => item.value > 0);
  const frictionChart = Object.entries(findings.reduce((counts,item) => { counts[item.issue] = (counts[item.issue] || 0) + 1; return counts; }, {})).map(([issue,cases]) => ({ issue, cases })).sort((a,b) => b.cases-a.cases).slice(0,6);
  if (showHome) return <StorefrontHome onEnter={() => setShowHome(false)} />;
  const isOverview = active === "Overview";
  const isQueue = active === "Friction queue";
  const today = new Intl.DateTimeFormat("en-IN", { day: "2-digit", month: "short", year: "numeric" }).format(new Date());

  const journeyChart = (summary?.journey || []).map(item => ({
    stage: item.stage, sessions: item.sessions
  }));

  const exportFindings = () => {
    const headers = ["case_id","customer_id","session_id","issue","stage","priority","status","recommended_action"];
    const rows = findings.map(item => headers.map(key => JSON.stringify(item[key] ?? "")).join(","));
    const blob = new Blob([[headers.join(","), ...rows].join("\n")], { type: "text/csv;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url; anchor.download = "tata-stores-cases.csv"; anchor.click();
    URL.revokeObjectURL(url);
  };

  return <div className="app-shell">
    <aside className={`sidebar ${mobileOpen ? "sidebar-open" : ""}`}>
      <div className="brand">
        <div className="brand-mark"><ShoppingBag size={19}/></div>
        <div><strong>TATA AURA</strong><span>RETAIL EXPERIENCE</span></div>
        <button className="mobile-close icon-button" onClick={() => setMobileOpen(false)} aria-label="Close menu"><X size={18}/></button>
      </div>
      <button className="store-switch"><span className="store-avatar">T</span><span className="store-copy"><strong>TATA Aura</strong><small>Operations workspace</small></span><ChevronDown size={15}/></button>
      <nav>
        {navGroups.map(group => <div className="nav-group" key={group.label}>
          <div className="nav-label">{group.label}</div>
          {group.items.map(item => <button key={item.name} className={`nav-item ${active === item.name ? "active" : ""}`} onClick={() => {setActive(item.name);setMobileOpen(false);}}>
            <item.icon size={17}/><span>{item.name}</span>{item.name === "Friction queue" && findings.length > 0 && <b>{findings.filter(f => !["resolved","dismissed"].includes(f.status)).length}</b>}
          </button>)}
        </div>)}
      </nav>
      <div className="sidebar-bottom">
        <div className="help-card"><div className="help-icon"><LifeBuoy size={17}/></div><strong>Need a hand?</strong><p>Visit the help centre or contact your operations administrator.</p><button onClick={() => showNotice("Contact your TATA Stores workspace administrator for support.")}>Support information <ArrowRight size={13}/></button></div>
        <div className="profile-row"><div className="profile-avatar">SA</div><div className="profile-copy"><strong>Store Administrator</strong><small>Operations team</small></div><MoreHorizontal size={18}/></div>
      </div>
    </aside>

    <main className="main-area">
      <header className="topbar">
        <div className="topbar-left"><button className="mobile-menu icon-button" onClick={() => setMobileOpen(true)} aria-label="Open menu"><Menu size={20}/></button><div className="breadcrumb"><button className="breadcrumb-home" onClick={() => setShowHome(true)}>TATA AURA</button> <ChevronRight size={14}/> <strong>{title}</strong></div></div>
        <div className="topbar-actions"><div className={`system-status ${error ? "service-error" : ""}`}><span/> {error ? "Service attention required" : loading ? "Connecting to services" : "Operations service connected"}</div><button className="icon-button notification" aria-label="Refresh data" onClick={loadData}><RefreshCw size={17}/></button><div className="topbar-date"><span>Today</span><strong>{today}</strong></div></div>
      </header>

      <div className="page-content">
        <div className="page-heading">
          <div><div className="eyebrow">TATA AURA · COMMERCE INTELLIGENCE</div><h1>{title}</h1><p>{isOverview ? "Monitor store performance and stay ahead of customer issues." : isQueue ? "Review, prioritize and manage customer journey issues." : `Review ${active.toLowerCase()} records from the connected operations database.`}</p></div>
          <div className="heading-actions">
            <button className="button button-secondary" onClick={exportFindings}><Download size={15}/> Export cases</button>
            <button className="button button-secondary" onClick={() => fileRef.current?.click()} disabled={working}><Upload size={15}/> Import CSV</button>
            <input ref={fileRef} type="file" accept=".csv,text/csv" hidden onChange={uploadFile}/>
            <button className="button button-primary" onClick={runSample} disabled={working}><Activity size={15}/>{working ? "Processing..." : "Load sample data"}</button>
          </div>
        </div>

        {notice && <div className="notice"><Check size={16}/>{notice}<button onClick={() => setNotice("")} aria-label="Dismiss"><X size={15}/></button></div>}
        {error && <div className="error-banner"><AlertCircle size={16}/><span>{error} Check that FastAPI and MySQL are running.</span><button onClick={loadData}>Retry</button></div>}
        {loading && <div className="loading-line"><LoaderCircle size={17}/> Loading live records from TATA Stores services…</div>}

        {isOverview ? <>
          <div className="metrics-grid">
            <Metric label="Total sessions" value={(summary?.sessions ?? 0).toLocaleString("en-IN")} note="Persisted customer sessions" icon={Users}/>
            <Metric label="Orders recorded" value={(summary?.orders ?? 0).toLocaleString("en-IN")} note="Purchase events in the database" icon={ShoppingCart}/>
            <Metric label="Checkout completion" value={`${summary?.checkout_completion ?? 0}%`} note="Orders / cart sessions" icon={PackageCheck}/>
            <Metric label="Open customer issues" value={(summary?.open_cases ?? 0).toLocaleString("en-IN")} note="Cases requiring action" icon={AlertCircle}/>
          </div>
          <section className="panel performance-panel">
            <div className="panel-heading"><div><h2>Customer journey progression</h2><p>Distinct sessions recorded at each journey stage</p></div><span className="live-data-tag">LIVE DATABASE DATA</span></div>
            <div className="journey-data-list">{journeyChart.map((item, index) => <div className="journey-data-row" key={item.stage}><span>{item.stage}</span><div className="journey-data-track"><i style={{width: `${summary?.journey?.[0]?.sessions ? item.sessions / summary.journey[0].sessions * 100 : 0}%`}}/></div><strong>{item.sessions.toLocaleString("en-IN")}</strong></div>)}</div>
            {!summary?.data_available && <div className="empty-state"><strong>No event data yet</strong><p>Load the labelled sample dataset or import your event CSV to populate this workspace.</p><button className="button button-primary" onClick={runSample} disabled={working}>Load sample dataset</button></div>}
            <div className="chart-foot"><span><strong>{(summary?.events ?? 0).toLocaleString("en-IN")}</strong> stored events</span><span><strong>{(summary?.customers ?? 0).toLocaleString("en-IN")}</strong> pseudonymous customers</span><span className="chart-foot-note">Counts from MySQL</span></div>
          </section>
          <div className="aura-chart-grid">
            <section className="panel chart-panel"><div className="panel-heading"><div><h2>Case status distribution</h2><p>Current recovery workflow</p></div></div>{statusChart.length ? <div className="dashboard-chart chart-medium"><ResponsiveContainer width="100%" height="100%"><PieChart><Pie data={statusChart} dataKey="value" nameKey="name" innerRadius={52} outerRadius={82} paddingAngle={4}>{statusChart.map((item,index)=><Cell key={item.name} fill={["#bd8c55","#7188a8","#4c9b7b","#c6c4c0"][index % 4]} />)}</Pie><Tooltip/><Legend verticalAlign="bottom" height={28}/></PieChart></ResponsiveContainer></div> : <div className="chart-empty">No case data available yet.</div>}</section>
            <section className="panel chart-panel"><div className="panel-heading"><div><h2>Top friction categories</h2><p>Most frequent detected issues</p></div></div>{frictionChart.length ? <div className="dashboard-chart chart-medium"><ResponsiveContainer width="100%" height="100%"><BarChart data={frictionChart} layout="vertical" margin={{top:4,right:12,left:5,bottom:0}}><CartesianGrid strokeDasharray="3 5" horizontal={false}/><XAxis type="number" allowDecimals={false}/><YAxis type="category" dataKey="issue" width={125} tick={{fontSize:9}}/><Tooltip/><Bar dataKey="cases" name="Cases" fill="#8c714e" radius={[0,5,5,0]}/></BarChart></ResponsiveContainer></div> : <div className="chart-empty">No friction findings available yet.</div>}</section>
          </div>
          <div className="lower-grid">
            <section className="panel issue-panel"><div className="panel-heading"><div><h2>Issues needing attention</h2><p>Latest persisted customer journey findings</p></div><button className="text-button" onClick={() => setActive("Friction queue")}>View queue <ArrowRight size={14}/></button></div><div className="issue-list">{findings.filter(f => !["resolved","dismissed"].includes(f.status)).slice(0,5).map(item => <div className="issue-row" key={item.id}><div className={`issue-symbol ${item.priority.toLowerCase()}`}><AlertCircle size={16}/></div><div className="issue-main"><strong>{item.issue}</strong><span>{item.customer_id} · {item.case_id}</span></div><Status value={item.status}/></div>)}</div>{findings.length === 0 && <div className="empty-state">No issues recorded. Import journey events to begin.</div>}</section>
            <section className="panel journey-panel"><div className="panel-heading"><div><h2>Case resolution</h2><p>Current workflow status</p></div></div><div className="funnel-list">{[{label:"Open / proposed",value:findings.filter(f=>f.status==="proposed").length},{label:"In progress",value:findings.filter(f=>f.status==="in_progress").length},{label:"Resolved",value:findings.filter(f=>f.status==="resolved").length}].map(row=><div className="funnel-item" key={row.label}><div className="funnel-meta"><span>{row.label}</span><strong>{row.value}</strong></div><div className="funnel-track"><div className="blue" style={{width:`${findings.length ? row.value/findings.length*100 : 0}%`}}/></div></div>)}</div><div className="conversion-foot"><span>All stored findings</span><strong>{findings.length}</strong></div></section>
          </div>
        </> : isQueue ? <section className="panel queue-panel"><div className="queue-toolbar"><div className="search-box"><Search size={16}/><input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search case, customer or issue"/></div><select value={priority} onChange={e => setPriority(e.target.value)}><option>All priorities</option><option>High</option><option>Medium</option><option>Low</option></select><button className="button button-secondary compact" onClick={() => {setQuery("");setPriority("All priorities");}}><SlidersHorizontal size={15}/> Reset filters</button></div><div className="table-scroll"><table><thead><tr><th>CASE</th><th>CUSTOMER</th><th>ISSUE</th><th>STAGE</th><th>PRIORITY</th><th>STATUS</th><th>RECOVERY ACTION</th><th/></tr></thead><tbody>{filteredFindings.map(item=><tr key={item.id}><td className="case-id">{item.case_id}</td><td>{item.customer_id}</td><td><strong>{item.issue}</strong><small className="cell-sub">{item.explanation}</small></td><td>{item.stage}</td><td><Status value={item.priority.toLowerCase() === "high" ? "High" : "Medium"}/></td><td><Status value={item.status}/></td><td className="action-cell">{item.recommended_action}</td><td>{item.status !== "resolved" && item.status !== "dismissed" ? <select className="case-action" value={item.status} disabled={working} onChange={e => updateStatus(item,e.target.value)}><option value="proposed">Open</option><option value="in_progress">In progress</option><option value="resolved">Resolve</option><option value="dismissed">Dismiss</option></select> : <Check className="resolved-check" size={16}/>}</td></tr>)}</tbody></table></div>{filteredFindings.length === 0 && <div className="empty-state">No cases match the selected filters.</div>}<div className="table-footer">Showing {filteredFindings.length} of {findings.length} persisted cases <span>Actions are saved to MySQL</span></div></section>
        : active === "Customer directory" ? <DataTable title="Customer directory" subtitle="Pseudonymous customer identifiers stored from imported journey events" headers={["CUSTOMER ID","SESSIONS","CREATED"]} rows={customers.map(c=>[c.external_id,c.sessions,c.created_at ? new Date(c.created_at).toLocaleString() : "—"])} empty="No customers found. Import journey event data to populate the directory."/>
        : active === "Orders & delivery" ? <DataTable title="Recorded orders" subtitle="Purchase completion events observed in the customer journey stream" headers={["EVENT ID","CUSTOMER","SESSION","EVENT TIME","STATUS"]} rows={orders.map(o=>[o.event_id,o.customer_id,o.session_id,new Date(o.event_time).toLocaleString(),o.status])} empty="No purchase events have been recorded yet."/>
        : active === "Payments" ? <DataTable title="Payment events" subtitle="Payment-related records captured from the journey event stream" headers={["EVENT ID","CUSTOMER","SESSION","EVENT TIME","STATUS"]} rows={payments.map(p=>[p.event_id,p.customer_id,p.session_id,new Date(p.event_time).toLocaleString(),p.status])} empty="No payment events have been recorded yet."/>
        : active === "Customer journeys" ? <section className="panel journey-panel"><div className="panel-heading"><div><h2>Journey stage summary</h2><p>Distinct sessions at each recorded stage</p></div><span className="live-data-tag">MYSQL</span></div><div className="funnel-list">{journeyChart.map(row=><div className="funnel-item" key={row.stage}><div className="funnel-meta"><span>{row.stage}</span><strong>{row.sessions.toLocaleString("en-IN")}</strong></div><div className="funnel-track"><div className="blue" style={{width:`${summary?.journey?.[0]?.sessions ? row.sessions/summary.journey[0].sessions*100 : 0}%`}}/></div></div>)}</div></section>
        : <section className="panel placeholder-panel"><div className="placeholder-icon"><Box size={25}/></div><h2>{active}</h2><p>This section is reserved for the next product delivery stage. Live customer, order, payment and friction data are already available through the connected API.</p><div className="placeholder-note"><ShieldCheck size={16}/> No unsupported or fabricated records are displayed.</div><button className="button button-secondary" onClick={() => setActive("Overview")}><ChevronLeft size={15}/> Back to overview</button></section>}

        <footer className="page-footer"><span>© 2026 TATA AURA · Hackathon concept</span><span><span className="footer-dot"/> {error ? "API connection needs attention" : "Connected operations workspace"} · Data sourced from MySQL</span><span>Privacy <i/> Terms <i/> <CircleHelp size={13}/> Help</span></footer>
      </div>
    </main>
  </div>;
}

function DataTable({ title, subtitle, headers, rows, empty }) {
  return <section className="panel queue-panel"><div className="panel-heading data-table-heading"><div><h2>{title}</h2><p>{subtitle}</p></div></div><div className="table-scroll"><table><thead><tr>{headers.map(h=><th key={h}>{h}</th>)}</tr></thead><tbody>{rows.map((row,i)=><tr key={i}>{row.map((cell,j)=><td key={j}>{cell}</td>)}</tr>)}</tbody></table></div>{rows.length===0 && <div className="empty-state">{empty}</div>}<div className="table-footer">Showing {rows.length} database records</div></section>;
}

export default App;
