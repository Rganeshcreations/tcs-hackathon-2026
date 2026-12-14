import { ArrowRight, ArrowUpRight, Activity, ShoppingBag, Globe2, Layers3, Zap } from "lucide-react";

export default function StorefrontHome({ onEnter }) {
  return <main className="aura-home" id="top">
    <nav className="aura-nav">
      <a className="aura-brand" href="#top"><span className="aura-brand-mark">T</span><span><b>TATA AURA</b><small>RETAIL EXPERIENCE PLATFORM</small></span></a>
      <div className="aura-nav-links"><a href="#experience">Experience</a><a href="#intelligence">Intelligence</a><a href="#ecosystem">Ecosystem</a></div>
      <button className="aura-nav-cta" onClick={onEnter}>Enter workspace <ArrowUpRight size={16}/></button>
    </nav>
    <section className="aura-hero">
      <div className="aura-hero-copy">
        <div className="aura-kicker"><span/> THE NEXT CHAPTER OF RETAIL</div>
        <h1>Every moment.<br/><em>Made meaningful.</em></h1>
        <p>A connected retail experience where discovery, service and intelligence move as one. Welcome to a more thoughtful way to shop and operate.</p>
        <div className="aura-hero-actions"><button className="aura-primary" onClick={onEnter}>Explore the platform <ArrowUpRight size={17}/></button><a className="aura-text-link" href="#experience">Discover the experience <ArrowRight size={15}/></a></div>
        <div className="aura-proof"><div className="aura-proof-avatars"><i>T</i><i>A</i><i>+</i></div><span>One connected view<br/><b>From first click to fulfilment</b></span></div>
      </div>
      <div className="aura-stage" aria-label="Animated three-dimensional retail composition">
        <div className="aura-orbit orbit-one"/><div className="aura-orbit orbit-two"/><div className="aura-orbit orbit-three"/><div className="aura-glow"/>
        <div className="aura-cube"><div className="cube-front"><ShoppingBag size={54}/><b>YOUR WORLD</b><small>DISCOVER MORE</small></div><div className="cube-side">AURA</div><div className="cube-top"/></div>
        <div className="aura-float-card card-left"><span><Zap size={17}/></span><small>SMART COMMERCE</small><b>Seamless by design</b></div>
        <div className="aura-float-card card-right"><span><Layers3 size={17}/></span><small>CONNECTED JOURNEYS</small><b>Every touchpoint, aligned</b></div>
        <div className="aura-sphere sphere-one"/><div className="aura-sphere sphere-two"/>
        <div className="aura-stage-caption"><span>01 / 03</span><span>RETAIL, REIMAGINED</span></div>
      </div>
      <div className="aura-hero-bottom"><span>BUILT AROUND PEOPLE</span><span>DESIGNED FOR WHAT'S NEXT</span><span>POWERED BY INSIGHT</span></div>
    </section>
    <section className="aura-experience" id="experience"><div className="aura-section-label">01 — THE EXPERIENCE</div><div className="aura-section-heading"><h2>More than a store.<br/><em>A connected universe.</em></h2><p>From product discovery to post-purchase care, bring every interaction into one considered experience.</p></div>
      <div className="aura-feature-grid">
        <article className="aura-feature feature-dark"><span>01 / DISCOVER</span><ShoppingBag size={26}/><h3>Find your next<br/>favourite.</h3><p>Thoughtful product discovery across a seamless retail journey.</p><div className="feature-orbit"/></article>
        <article className="aura-feature feature-sand"><span>02 / CONNECT</span><Globe2 size={26}/><h3>One journey.<br/>Every channel.</h3><p>Keep every touchpoint connected, consistent and clear.</p><div className="feature-rings"/></article>
        <article className="aura-feature feature-blue"><span>03 / UNDERSTAND</span><Activity size={26}/><h3>See what<br/>matters.</h3><p>Turn journey signals into practical operational decisions.</p><div className="feature-bars"><i/><i/><i/><i/><i/></div></article>
      </div>
    </section>
    <section className="aura-intelligence" id="intelligence"><div><div className="aura-section-label">02 — INTELLIGENCE</div><h2>Clarity behind<br/><em>every customer moment.</em></h2></div><p>See where journeys slow down, understand the evidence and coordinate recovery with a single operations workspace.</p><button className="aura-primary" onClick={onEnter}>Open operations workspace <ArrowUpRight size={17}/></button></section>
    <section className="aura-ecosystem" id="ecosystem"><div className="aura-section-label">03 — THE ECOSYSTEM</div><h2>One platform.<br/><em>Many possibilities.</em></h2><div className="aura-ecosystem-line"><span>DISCOVERY</span><i/><span>COMMERCE</span><i/><span>FULFILMENT</span><i/><span>INSIGHT</span></div></section>
    <footer className="aura-footer"><a className="aura-brand" href="#top"><span className="aura-brand-mark">T</span><span><b>TATA AURA</b><small>RETAIL EXPERIENCE PLATFORM</small></span></a><span>Hackathon concept · TATA-inspired demo identity</span><button onClick={onEnter}>Go to workspace <ArrowRight size={15}/></button></footer>
  </main>;
}
