import { useMemo, useState } from "react";
import {
  Activity, AlertCircle, ArrowDownRight, ArrowRight, ArrowUpRight, Bell,
  Box, CalendarDays, Check, ChevronDown, ChevronLeft, ChevronRight,
  CircleHelp, Clock3, CreditCard, Download, Filter, LayoutDashboard,
  LifeBuoy, Menu, MoreHorizontal, PackageCheck, Search, Settings,
  ShieldCheck, ShoppingBag, ShoppingCart, SlidersHorizontal, Users,
  X
} from "lucide-react";
import {
  Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis
} from "recharts";

const journeyData = [
  { day: "Mon", visits: 4200, orders: 1180 },
  { day: "Tue", visits: 4650, orders: 1260 },
  { day: "Wed", visits: 4380, orders: 1195 },
  { day: "Thu", visits: 5120, orders: 1420 },
  { day: "Fri", visits: 5480, orders: 1510 },
  { day: "Sat", visits: 6250, orders: 1740 },
  { day: "Sun", visits: 5860, orders: 1625 },
];

const initialCases = [
  { id: "CASE-1048", customer: "Olivia Martin", initials: "OM", issue: "Payment declined", detail: "Card authorization failed at checkout", stage: "Payment", priority: "High", age: "8 min ago", status: "Open" },
  { id: "CASE-1047", customer: "Noah Williams", initials: "NW", issue: "Delivery running late", detail: "Shipment is 2 days beyond estimate", stage: "Delivery", priority: "High", age: "21 min ago", status: "In review" },
  { id: "CASE-1046", customer: "Emma Davis", initials: "ED", issue: "Cart not completed", detail: "Items added; no order recorded in session", stage: "Checkout", priority: "Medium", age: "34 min ago", status: "Open" },
  { id: "CASE-1045", customer: "Liam Brown", initials: "LB", issue: "Customer complaint", detail: "Customer reported an item arrived damaged", stage: "Support", priority: "Medium", age: "52 min ago", status: "Resolved" },
  { id: "CASE-1044", customer: "Ava Wilson", initials: "AW", issue: "Payment declined", detail: "Payment gateway returned a failed status", stage: "Payment", priority: "High", age: "1 hr ago", status: "In review" },
];

const navGroups = [
  { label: "WORKSPACE", items: [
    { name: "Overview", icon: LayoutDashboard },
    { name: "Customer journeys", icon: Activity },
    { name: "Friction queue", icon: AlertCircle, badge: "12" },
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

function Metric({ label, value, change, positive, icon: Icon, note }) {
  return <article className="metric-card">
    <div className="metric-top"><span>{label}</span><span className="metric-icon"><Icon size={17}/></span></div>
    <div className="metric-value">{value}</div>
    <div className="metric-bottom"><span className={positive ? "trend positive" : "trend negative"}>{positive ? <ArrowUpRight size={14}/> : <ArrowDownRight size={14}/>} {change}</span><span className="metric-note">{note}</span></div>
  </article>;
}

function Status({ value }) {
  return <span className={`status status-${value.toLowerCase().replaceAll(" ", "-")}`}><i/>{value}</span>;
}

function App() {
  const [active, setActive] = useState("Overview");
  const [cases, setCases] = useState(initialCases);
  const [query, setQuery] = useState("");
  const [priority, setPriority] = useState("All priorities");
  const [mobileOpen, setMobileOpen] = useState(false);
  const [range, setRange] = useState("Last 7 days");
  const [notice, setNotice] = useState("");

  const filteredCases = useMemo(() => cases.filter(item => {
    const matchesText = [item.id, item.customer, item.issue, item.stage].join(" ").toLowerCase().includes(query.toLowerCase());
    return matchesText && (priority === "All priorities" || item.priority === priority);
  }), [cases, query, priority]);

  const resolveCase = (id) => {
    setCases(prev => prev.map(item => item.id === id ? { ...item, status: "Resolved" } : item));
    setNotice(`${id} marked as resolved.`);
    window.setTimeout(() => setNotice(""), 2800);
  };

  const title = active === "Overview" ? "Overview" : active;
  const isOverview = active === "Overview";
  const isQueue = active === "Friction queue";

  return <div className="app-shell">
    <aside className={`sidebar ${mobileOpen ? "sidebar-open" : ""}`}>
      <div className="brand">
        <div className="brand-mark"><ShoppingBag size={19}/></div>
        <div><strong>northstar</strong><span>COMMERCE OPERATIONS</span></div>
        <button className="mobile-close icon-button" onClick={() => setMobileOpen(false)} aria-label="Close menu"><X size={18}/></button>
      </div>
      <button className="store-switch"><span className="store-avatar">N</span><span className="store-copy"><strong>Northstar Store</strong><small>Enterprise plan</small></span><ChevronDown size={15}/></button>
      <nav>
        {navGroups.map(group => <div className="nav-group" key={group.label}>
          <div className="nav-label">{group.label}</div>
          {group.items.map(item => <button key={item.name} className={`nav-item ${active === item.name ? "active" : ""}`} onClick={() => {setActive(item.name);setMobileOpen(false);}}>
            <item.icon size={17}/><span>{item.name}</span>{item.badge && <b>{item.badge}</b>}
          </button>)}
        </div>)}
      </nav>
      <div className="sidebar-bottom">
        <div className="help-card"><div className="help-icon"><LifeBuoy size={17}/></div><strong>Need a hand?</strong><p>Visit the help centre or contact our support team.</p><button onClick={() => setNotice("Help centre is a demo placeholder in this UI phase.")}>Visit help centre <ArrowRight size={13}/></button></div>
        <div className="profile-row"><div className="profile-avatar">JD</div><div className="profile-copy"><strong>Jordan Davis</strong><small>Store administrator</small></div><MoreHorizontal size={18}/></div>
      </div>
    </aside>

    <main className="main-area">
      <header className="topbar">
        <div className="topbar-left"><button className="mobile-menu icon-button" onClick={() => setMobileOpen(true)} aria-label="Open menu"><Menu size={20}/></button><div className="breadcrumb">Workspace <ChevronRight size={14}/> <strong>{title}</strong></div></div>
        <div className="topbar-actions"><div className="system-status"><span/> All systems operational</div><button className="icon-button notification" aria-label="Notifications" onClick={() => setNotice("You are all caught up.")}><Bell size={18}/><i/></button><div className="topbar-date"><span>Today</span><strong>14 Dec 2026</strong></div></div>
      </header>

      <div className="page-content">
        <div className="page-heading">
          <div><div className="eyebrow">COMMERCE OPERATIONS</div><h1>{title}</h1><p>{isOverview ? "Monitor store performance and stay ahead of customer issues." : isQueue ? "Review, prioritize and resolve customer journey issues." : `Manage your store's ${active.toLowerCase()} in one place.`}</p></div>
          <div className="heading-actions"><button className="button button-secondary" onClick={() => setNotice("Report export will be enabled when reporting services are connected.")}><Download size={15}/> Export</button><button className="button button-primary" onClick={() => setNotice("Your workspace is up to date.")}><Activity size={15}/> Live overview</button></div>
        </div>

        {notice && <div className="notice"><Check size={16}/>{notice}<button onClick={() => setNotice("")} aria-label="Dismiss"><X size={15}/></button></div>}

        {isOverview ? <>
          <div className="metrics-grid">
            <Metric label="Total sessions" value="35,940" change="8.2%" positive note="vs. previous 7 days" icon={Users}/>
            <Metric label="Orders placed" value="8,930" change="5.6%" positive note="vs. previous 7 days" icon={ShoppingCart}/>
            <Metric label="Checkout completion" value="24.8%" change="1.4%" positive note="vs. previous 7 days" icon={PackageCheck}/>
            <Metric label="Open customer issues" value={String(cases.filter(c => c.status !== "Resolved").length + 7)} change="3.1%" positive={false} note="vs. previous 7 days" icon={AlertCircle}/>
          </div>
          <section className="panel performance-panel">
            <div className="panel-heading"><div><h2>Store performance</h2><p>Traffic and completed orders over time</p></div><div className="panel-actions"><span className="legend"><i className="legend-visits"/> Sessions</span><span className="legend"><i className="legend-orders"/> Orders</span><button className="select-button" onClick={() => setRange(range === "Last 7 days" ? "Last 30 days" : "Last 7 days")}>{range}<ChevronDown size={14}/></button></div></div>
            <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><AreaChart data={journeyData} margin={{top:12,right:8,left:-18,bottom:0}}><defs><linearGradient id="visitFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#4779e8" stopOpacity={0.17}/><stop offset="100%" stopColor="#4779e8" stopOpacity={0}/></linearGradient><linearGradient id="orderFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#20a783" stopOpacity={0.13}/><stop offset="100%" stopColor="#20a783" stopOpacity={0}/></linearGradient></defs><CartesianGrid stroke="#edf0f4" vertical={false}/><XAxis dataKey="day" axisLine={false} tickLine={false} tick={{fill:"#8993a3",fontSize:12}} dy={10}/><YAxis axisLine={false} tickLine={false} tick={{fill:"#8993a3",fontSize:12}}/><Tooltip contentStyle={{border:"1px solid #e8ebf0",borderRadius:10,boxShadow:"0 8px 24px #18243a12"}}/><Area type="monotone" dataKey="visits" name="Sessions" stroke="#4779e8" strokeWidth={2.5} fill="url(#visitFill)"/><Area type="monotone" dataKey="orders" name="Orders" stroke="#20a783" strokeWidth={2.5} fill="url(#orderFill)"/></AreaChart></ResponsiveContainer></div>
            <div className="chart-foot"><span><strong>35,940</strong> total sessions</span><span><strong>8,930</strong> completed orders</span><span className="chart-foot-note">Illustrative demo data</span></div>
          </section>
          <div className="lower-grid">
            <section className="panel issue-panel"><div className="panel-heading"><div><h2>Issues needing attention</h2><p>Latest customer journey interruptions</p></div><button className="text-button" onClick={() => setActive("Friction queue")}>View queue <ArrowRight size={14}/></button></div><div className="issue-list">{cases.filter(c => c.status !== "Resolved").slice(0,4).map(item => <div className="issue-row" key={item.id}><div className={`issue-symbol ${item.priority.toLowerCase()}`}>{item.stage === "Payment" ? <CreditCard size={16}/> : item.stage === "Delivery" ? <PackageCheck size={16}/> : <ShoppingCart size={16}/>}</div><div className="issue-main"><strong>{item.issue}</strong><span>{item.customer} · {item.id}</span></div><Status value={item.priority}/><span className="issue-age">{item.age}</span></div>)}</div></section>
            <section className="panel journey-panel"><div className="panel-heading"><div><h2>Journey conversion</h2><p>Session progression by stage</p></div><button className="icon-button" aria-label="More journey options"><MoreHorizontal size={18}/></button></div><div className="funnel-list">{[{label:"Product views",value:35940,width:100,color:"blue"},{label:"Added to cart",value:18420,width:51,color:"blue"},{label:"Checkout started",value:12160,width:34,color:"blue"},{label:"Orders placed",value:8930,width:25,color:"green"}].map(row=><div className="funnel-item" key={row.label}><div className="funnel-meta"><span>{row.label}</span><strong>{row.value.toLocaleString("en-US")}</strong></div><div className="funnel-track"><div className={row.color} style={{width:`${row.width}%`}}/></div></div>)}</div><div className="conversion-foot"><span>Overall session-to-order</span><strong>24.8%</strong></div></section>
          </div>
        </> : isQueue ? <section className="panel queue-panel"><div className="queue-toolbar"><div className="search-box"><Search size={16}/><input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search cases, customers or issue types"/></div><select value={priority} onChange={e => setPriority(e.target.value)}><option>All priorities</option><option>High</option><option>Medium</option></select><button className="button button-secondary compact" onClick={() => {setQuery("");setPriority("All priorities");}}><SlidersHorizontal size={15}/> Reset filters</button></div><div className="table-scroll"><table><thead><tr><th>CASE</th><th>CUSTOMER</th><th>ISSUE</th><th>STAGE</th><th>PRIORITY</th><th>LAST UPDATED</th><th>STATUS</th><th/></tr></thead><tbody>{filteredCases.map(item=><tr key={item.id}><td className="case-id">{item.id}</td><td><div className="customer-cell"><span className="customer-avatar">{item.initials}</span>{item.customer}</div></td><td><strong>{item.issue}</strong><small className="cell-sub">{item.detail}</small></td><td>{item.stage}</td><td><Status value={item.priority}/></td><td className="muted">{item.age}</td><td><Status value={item.status}/></td><td>{item.status !== "Resolved" ? <button className="resolve-button" onClick={() => resolveCase(item.id)} title="Mark resolved"><Check size={15}/></button> : <Check className="resolved-check" size={16}/>}</td></tr>)}</tbody></table></div>{filteredCases.length === 0 && <div className="empty-state">No cases match your filters.</div>}<div className="table-footer">Showing {filteredCases.length} of {cases.length} recent cases <span>Demo records · Connected data arrives in Part 2</span></div></section> : <section className="panel placeholder-panel"><div className="placeholder-icon"><Box size={25}/></div><h2>{active}</h2><p>This workspace section is part of the product structure. Its live data and workflows will be connected in the next implementation phase.</p><div className="placeholder-note"><ShieldCheck size={16}/> Navigation and page structure are ready. No customer records are being modified.</div><button className="button button-secondary" onClick={() => setActive("Overview")}><ChevronLeft size={15}/> Back to overview</button></section>}

        <footer className="page-footer"><span>© 2026 Northstar Commerce</span><span><span className="footer-dot"/> Workspace preview · Sample figures are illustrative</span><span>Privacy <i/> Terms <i/> <CircleHelp size={13}/> Help</span></footer>
      </div>
    </main>
  </div>;
}

export default App;
