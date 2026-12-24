"""Generate all public static pages. No runtime framework or external dependencies."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
BASE = "https://sreearravind.github.io/IndusDatum-site/"
EMAIL = "arravindmani.505@gmail.com"
PORTFOLIO = "https://sreearravind.github.io/sreearravind-site/"
FDIP_DEMO = "https://fatiguedbms-feo394nhh75ex5cfn6ua4t.streamlit.app/"
MDIP_DEMO = "https://mdipv10-fhp7vphy3y29eoypp8papppp.streamlit.app/"
FDIP_UI = "https://github.com/sreearravind/fatigue_DBMS"
FDIP_RESEARCH = "https://github.com/sreearravind/Fatigue-Data-Infrastructure-for-Reliability-Analytics"
MDIP_PUBLIC = "https://github.com/sreearravind/MDIP-Research-Showcase"
DOI = "https://doi.org/10.1007/s11665-026-14593-5"
POSTER = PORTFOLIO + "3MT-poster.html"
NAV = [("Home","index.html"),("Platforms","platforms.html"),("Research","research.html"),("Applications","applications.html"),("About","about.html"),("Contact","contact.html")]

def brand():
    return '<span class="mark" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span>Indus<span class="brand-accent">Datum</span></span>'

def btn(label,href,kind="primary",ext=False):
    return f'<a class="button {kind}" href="{escape(href)}"{ " target=\"_blank\" rel=\"noopener noreferrer\"" if ext else ""}>{escape(label)} <span aria-hidden="true">{"↗" if ext else "→"}</span></a>'

def link(label,href,ext=False):
    return f'<a class="text-link" href="{escape(href)}"{ " target=\"_blank\" rel=\"noopener noreferrer\"" if ext else ""}>{escape(label)} <span aria-hidden="true">{"↗" if ext else "→"}</span></a>'

def actions(*links): return '<div class="actions">' + ''.join(links) + '</div>'
def eyebrow(text): return f'<p class="eyebrow">{escape(text)}</p>'
def intro(kicker,title,body=""):
    return f'<header class="section-intro">{eyebrow(kicker)}<h2>{title}</h2>{f"<p>{body}</p>" if body else ""}</header>'
def section(id,body,cls=""):
    return f'<section id="{id}" class="section {cls}"><div class="wrap">{body}</div></section>'
def pill(label,kind=""): return f'<span class="pill {kind}"><span aria-hidden="true"></span>{label}</span>'
def note(text): return f'<p class="note">{text}</p>'
def item(title,body): return f'<li><strong>{title}</strong><p>{body}</p></li>'
def grid(*items, cls="grid-3"): return f'<div class="{cls}">' + ''.join(items) + '</div>'
def mini(title,body,icon=""):
    return f'<article class="mini"><div class="mini-icon" aria-hidden="true">{icon}</div><h3>{title}</h3><p>{body}</p></article>'

def header(active):
    nav=""
    for label,href in NAV:
        current = active==href or (href=="platforms.html" and active in ("fdip.html","mdip.html"))
        if label=="Platforms":
            nav += f'<div class="nav-platform"><a href="{href}"{" aria-current=\"page\"" if current else ""}>Platforms</a><button class="drop-toggle" type="button" aria-label="Show platform links" aria-expanded="false" aria-controls="platform-menu">⌄</button><div id="platform-menu" class="dropdown"><a href="fdip.html">FDIP <small>Fatigue data</small></a><a href="mdip.html">MDIP <small>Manufacturing data</small></a></div></div>'
        else:
            nav += f'<a href="{href}"{" aria-current=\"page\"" if current else ""} class="{ "nav-contact" if label=="Contact" else ""}">{label}</a>'
    return f'<a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="wrap nav-wrap"><a class="brand" href="index.html" aria-label="IndusDatum home">{brand()}</a><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu <span aria-hidden="true">☰</span></button><nav class="main-nav" id="main-nav" aria-label="Main navigation">{nav}</nav></div></header>'

def footer():
    return f'<footer class="footer"><div class="wrap footer-grid"><div><a class="brand" href="index.html">{brand()}</a><p>Materials intelligence for reliable manufacturing.</p><p class="fine">Founder-led research and technology venture · Tamil Nadu, India</p></div><div><h2>Platforms</h2><a href="fdip.html">FDIP</a><a href="mdip.html">MDIP</a><a href="research.html">Research</a></div><div><h2>Company</h2><a href="applications.html">Applications</a><a href="about.html">About</a><a href="contact.html">Contact</a></div><div><h2>Connect</h2><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{PORTFOLIO}" target="_blank" rel="noopener noreferrer">Founder portfolio ↗</a></div></div><div class="wrap footer-bottom"><span>© 2026 IndusDatum</span><span>Research-stage initiative. No production certification or commercial deployment claimed.</span></div></footer>'

def page(file,title,description,body):
    full = "IndusDatum — " + title
    canonical = BASE + ("" if file=="index.html" else file)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="IndusDatum">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}assets/img/social.png">
<meta property="og:image:alt" content="IndusDatum — Materials Intelligence for Reliable Manufacturing">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B1828">
<link rel="icon" href="assets/img/favicon.png" type="image/png">
<link rel="stylesheet" href="assets/css/site.css">
<script defer src="assets/js/site.js"></script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"IndusDatum","url":BASE,"description":description})}</script>
</head>
<body>{header(file)}<main id="main" tabindex="-1">{body}</main>{footer()}</body>
</html>'''
    (OUT / file).write_text(html, encoding="utf-8")

def subhero(kicker,title,body,cta="",side=""):
    return f'<section class="subhero dark"><div class="wrap subhero-grid"><div><a class="breadcrumb" href="index.html">Home</a><span class="breadcrumb-sep"> / </span><span class="breadcrumb">{kicker}</span>{eyebrow(kicker)}<h1>{title}</h1><p class="lead">{body}</p>{cta}</div>{side}</div></section>'

def trace_visual():
    return '''<div class="trace-visual" role="img" aria-label="Conceptual engineering data lineage from material and processes through inspection, reliability and engineer review">
      <div class="trace-head"><span>ENGINEERING DATA LINEAGE</span><span class="trace-live"><i></i> Concept</span></div>
      <div class="trace-row"><div class="trace-node"><span class="node-dot"></span><strong>Material</strong><small>Alloy · lot</small></div><span class="trace-arrow">→</span><div class="trace-node"><span class="node-dot"></span><strong>Process</strong><small>Route · history</small></div><span class="trace-arrow">→</span><div class="trace-node"><span class="node-dot"></span><strong>Inspection</strong><small>Test · evidence</small></div></div>
      <div class="trace-stem"></div><div class="trace-hub"><span class="hub-icon" aria-hidden="true">▦</span><div><strong>Traceable data foundation</strong><small>Linked records · provenance · validation</small></div></div><div class="trace-stem"></div>
      <div class="trace-branches"><div class="trace-result"><span class="trace-code">FDIP</span><strong>Fatigue &amp; reliability</strong><div class="micro-bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div><div class="trace-result"><span class="trace-code">MDIP</span><strong>Quality &amp; traceability</strong><div class="mini-records" aria-hidden="true"><i></i><i></i><i></i></div></div></div>
      <div class="trace-review"><span>↓</span> Engineer-reviewed decisions</div><div class="trace-foot">Conceptual architecture · not live operational data</div>
    </div>'''

def platform_card(kind):
    if kind=="fdip":
        visual='<div class="platform-art fatigue-art" aria-hidden="true"><div class="art-label">PROCESS → PERFORMANCE</div><div class="loop"><i></i><i></i><i></i><i></i></div><span class="art-foot">CYCLIC RESPONSE · CONCEPT</span></div>'
        return f'<article class="platform-card">{visual}<div class="platform-content">{pill("Research software + demo","research")}<h3>FDIP</h3><p class="platform-name">Fatigue Data Infrastructure Platform</p><p>Link processing, structure, properties and cyclic response to fatigue performance. Explore transparent reliability analytics and route-aware model assessment.</p>{actions(btn("Explore FDIP","fdip.html","dark-btn"),link("Live demo",FDIP_DEMO,True))}</div></article>'
    visual='<div class="platform-art factory-art" aria-hidden="true"><div class="art-label">MANUFACTURING RECORD LINKAGE</div><div class="record-flow"><div>LOT</div><span>→</span><div>BATCH</div><span>→</span><div>QC</div></div><div class="record-lines"><i></i><i></i><i></i></div><span class="art-foot">TRACEABILITY · CONCEPT</span></div>'
    return f'<article class="platform-card">{visual}<div class="platform-content">{pill("Implemented backend prototype","prototype")}<h3>MDIP</h3><p class="platform-name">Manufacturing Data Intelligence Platform</p><p>Transform disconnected material, production and inspection records into governed manufacturing evidence for quality decisions and future analytics.</p>{actions(btn("Explore MDIP","mdip.html","dark-btn"),link("Live demo",MDIP_DEMO,True))}</div></article>'

def architecture():
    stages=[("Ingest","Lab tests · CSV · XLSX","Data acquisition"),("Govern","Map · validate · link","Data foundation"),("Analyse","Statistics · reliability","FDIP research; MDIP roadmap"),("Model","Route-aware ML · scrap-risk","FDIP research; MDIP proposed"),("Decide","Engineer review · action","Human-in-the-loop")]
    return '<ol class="architecture">'+''.join(f'<li><div class="stage-number">{i+1:02}</div><h3>{title}</h3><p>{detail}</p><small>{status}</small></li>' for i,(title,detail,status) in enumerate(stages))+'</ol>'+note('Conceptual common architecture. FDIP supports research analytics; MDIP currently provides the governance and traceability foundation. Factory analytics, predictive scrap-risk and industrial outcomes remain unvalidated.')

def intelligence_funnel():
    """Responsive, scroll-linked conceptual data flow; all labels remain ordinary HTML."""
    sources=[
        ("∿","Machines &amp; sensors","Machine logs · signals"),
        ("◇","CAD &amp; drawings","Geometry · tolerances"),
        ("▤","Standards &amp; rule books","Requirements · rules"),
        ("✓","Quality &amp; inspection","Measurements · defects"),
        ("◫","Materials &amp; lab tests","Properties · test results"),
        ("▦","Production records","Lots · process history"),
    ]
    inputs=''.join(f'<li><span class="flow-source-icon" aria-hidden="true">{icon}</span><strong>{title}</strong><span>{detail}</span></li>' for icon,title,detail in sources)
    outputs=[
        ("Quality signals","Scrap and process trends"),
        ("Reliability estimates","Fatigue risk and uncertainty"),
        ("Traceable evidence","Linked records and requirements"),
        ("Decision options","Priorities for engineer review"),
    ]
    output_cards=''.join(f'<li><strong>{title}</strong><span>{detail}</span></li>' for title,detail in outputs)
    return f'''<div class="intelligence-flow" data-intelligence-flow aria-label="Conceptual data-to-decision funnel">
      <header class="flow-heading"><h3>Industrial data sources</h3><span>Conceptual workflow</span></header>
      <ul class="flow-inputs" data-flow-stage="inputs">{inputs}</ul>
      <div class="flow-convergence" data-flow-feed aria-hidden="true">
        <span class="flow-wire wire-1"></span><span class="flow-wire wire-2"></span><span class="flow-wire wire-3"></span><span class="flow-wire wire-4"></span><span class="flow-wire wire-5"></span><span class="flow-wire wire-6"></span>
        <i class="flow-packet" data-origin="8.33"></i><i class="flow-packet" data-origin="25"></i><i class="flow-packet" data-origin="41.67"></i><i class="flow-packet" data-origin="58.33"></i><i class="flow-packet" data-origin="75"></i><i class="flow-packet" data-origin="91.67"></i>
      </div>
      <div class="funnel-stack">
        <div class="funnel-layer funnel-govern" data-flow-stage="govern">
          <div class="funnel-surface" aria-hidden="true"></div>
          <div class="funnel-layer-content">
            <span class="flow-stage-label">Data integration &amp; governance</span>
            <h3>Make fragmented records trustworthy.</h3>
            <p>Ingest · standardise · validate · link · preserve provenance</p>
          </div>
        </div>
        <div class="flow-throat" aria-hidden="true"><i></i></div>
        <div class="funnel-layer funnel-intelligence" data-flow-stage="intelligence">
          <div class="funnel-surface" aria-hidden="true"></div>
          <div class="funnel-layer-content">
            <span class="flow-stage-label">Hybrid intelligence engine</span>
            <h3>Transform data into engineering insight.</h3>
            <ul class="engine-methods">
              <li>Statistical &amp; reliability analysis</li><li>Machine learning</li>
              <li>Physics-informed models</li><li>Engineering rules &amp; knowledge retrieval</li>
            </ul>
            <p>Method selection depends on data quality, engineering context and validation.</p>
          </div>
        </div>
        <div class="flow-throat" aria-hidden="true"><i></i></div>
        <div class="funnel-layer funnel-review" data-flow-stage="review">
          <div class="funnel-surface" aria-hidden="true"></div>
          <div class="funnel-layer-content">
            <span class="flow-stage-label">Engineering validation</span>
            <h3>Check evidence and uncertainty.</h3>
            <p>Context · assumptions · verification · engineer review</p>
          </div>
        </div>
        <div class="flow-outlet" aria-hidden="true"><span></span><i></i></div>
      </div>
      <div class="flow-output" data-flow-stage="outputs">
        <header class="flow-output-header"><span class="output-mark" aria-hidden="true">✓</span><div><span class="flow-stage-label">Meaningful output</span><h3>Engineering decision support</h3></div></header>
        <ul class="flow-results">{output_cards}</ul>
        <p class="flow-review-note">Decision support, not autonomous decision-making. Engineers assess the evidence before acting.</p>
      </div>
      <div class="flow-boundary"><strong>Research-stage technology vision</strong><p>FDIP implements research analytics and route-aware ML. MDIP implements core data governance and traceability. Machine and CAD integration, standards-aware retrieval, advanced models and factory decision workflows are proposed directions, subject to authorised data access and industrial validation.</p></div>
    </div>'''

def applications_cards():
    return grid(
        mini("Manufacturing MSMEs","Digitise material intake, batches and process records to improve evidence retrieval.","▦"),
        mini("Automotive components","Proposed MDIP-SR pilot for a recurring rejection in one component family.","↳"),
        mini("Quality &amp; compliance","Link inspections, specifications and supporting documents for engineering review.","✓"),
        mini("Fatigue &amp; reliability","Preserve processing histories and compare cyclic performance in materials R&amp;D.","∿"),cls="grid-4")

def evidence():
    return '''<div class="evidence-metrics"><div><strong>17</strong><span>processing routes</span></div><div><strong>85</strong><span>expanded sample-level records</span></div><div><strong>159,967</strong><span>cycle-level records</span></div></div>'''+note('FDIP publication dataset: experimentally anchored and expanded. The 85 records are not 85 independent fatigue tests.')

def publication_list():
    return f'''<div class="publication-list">
    <article class="publication featured"><div>{pill("Published · 2026","research")}<h3>Fatigue Data Infrastructure for Reliability Analytics: A Relational Database Framework for Traceable Fatigue Knowledge Integration</h3><p>Sreearravind Mani and Ramesh Kumar Subramanian · Journal of Materials Engineering and Performance</p><p>Database traceability, statistical reliability analysis and route-aware machine learning.</p>{actions(link("DOI 10.1007/s11665-026-14593-5",DOI,True),link("Research repository",FDIP_RESEARCH,True))}</div></article>
    <article class="publication"><div>{pill("Accepted · 29 Oct 2026","accepted")}<h3>Porosity-Controlled Fatigue Life Prediction in LPBF Aluminium Alloys: A Review and Physics-Informed Data-Driven Framework</h3><p>Journal of Materials Engineering and Performance</p><p>Research framework with controlled synthetic modelling; not independent experimental model validation.</p></div></article>
    <article class="publication"><div>{pill("Accepted · 9 Dec 2026","accepted")}<h3>From XCT Inspection to Residual Fatigue Risk in Additively Manufactured Aluminium: A Failure-Prevention Framework</h3><p>Journal of Failure Analysis and Prevention</p><p>Acceptance recorded; DOI and publication details not yet established in the available record.</p></div></article>
    </div>'''

def milestones():
    return '''<div class="milestones">
    <article><div class="date">July–August 2026</div><div><h3>NASSCOM Applied Research Bridge</h3><p>Shortlisted for an automotive scrap-rate reduction challenge following SME evaluation; final industry interaction completed in August. No selection for deployment or corporate partnership is claimed.</p></div></article>
    <article><div class="date">December 2026</div><div><h3>BHASKAR · Startup India</h3><p>Registered Startup Founder and completed professional founder profile on the Bharat Startup Knowledge Access Registry.</p></div></article>
    <article><div class="date">December 2026</div><div><h3>StartupTN</h3><p>Updated venture profile, technology initiatives, research achievements and commercialisation objectives across advanced manufacturing, automotive, analytics and software focus sectors.</p></div></article></div>'''+note("These are ecosystem engagement milestones. They do not establish legal incorporation, DPIIT recognition, endorsement, funding or commercial deployment.")

def founder():
    return f'''<div class="founder-grid"><figure class="founder-photo"><img src="assets/img/founder.webp" width="695" height="720" loading="lazy" alt="Dr. Sreearravind Mani at a professional meeting"><figcaption>Founder &amp; Technology Lead</figcaption></figure><div>{eyebrow("Founder-led research")}<h2>Dr. Sreearravind M</h2><p class="lead">Materials engineer, fatigue researcher and developer of industrial data infrastructure.</p><p>PhD in Mechanical Engineering, SASTRA Deemed University. His research spans processing–microstructure–property relationships, low-cycle fatigue, probabilistic reliability and engineering data systems. IndusDatum translates these research methods into data tools for manufacturing quality and reliability.</p>{actions(btn("Professional portfolio",PORTFOLIO,"dark-btn",True),link("About IndusDatum","about.html"))}</div></div>'''

def contact_cta():
    return f'''<div class="contact-banner"><div>{eyebrow("Work with IndusDatum")}<h2>Explore a research collaboration or industrial pilot.</h2><p>Connect on engineering data, manufacturing traceability, fatigue analytics or mentorship. We welcome bounded, permissioned pilot discussions.</p></div><div>{btn("Contact IndusDatum","contact.html")}</div></div>'''

# Homepage
home = f'''<section class="hero dark" id="top"><div class="wrap hero-grid"><div class="hero-copy">{eyebrow("Research-driven industrial technology")}<h1>Materials Intelligence<br><span>for Reliable</span><br>Manufacturing.</h1><p class="lead">Connecting materials science, manufacturing data and machine learning to make engineering evidence traceable, interpretable and useful.</p>{actions(btn("Explore platforms","#platforms"),btn("View research","#research","outline"))}<a class="hero-flow-link" href="#architecture">Follow the data flow <span aria-hidden="true">↓</span></a><p class="hero-status"><span></span> Research-stage platforms · Industrial validation pending</p></div>{trace_visual()}</div></section>
<div class="capability-strip"><div class="wrap"><span>Materials informatics</span><span>Fatigue engineering</span><span>Industrial AI</span><span>Industry 4.0</span></div></div>'''
home += section("challenge",intro("The industrial challenge","Manufacturing evidence is too often disconnected.","From raw material intake to final inspection, engineering records are often scattered across files, machine exports and paper reports.")+grid(mini("Fragmented records","Different sources, naming conventions and spreadsheets make data difficult to connect.","▤"),mini("Limited traceability","Finding the link between a rejected part, its batch and process history takes time.","↳"),mini("Reliability gaps","Without consistent evidence and validation, statistical and ML insights are harder to trust.","∿")))
home += section("architecture",intro("Technology architecture","From fragmented data to informed decisions.","The IndusDatum vision: connect diverse industrial evidence, govern it, apply appropriate analytical methods and support engineering judgement.")+intelligence_funnel(),"dark flow-section")
home += section("platforms",intro("Technology platforms","Two platforms. One engineering philosophy.","Start with data integrity, preserve the evidence, and build analysis around engineering context.")+grid(platform_card("fdip"),platform_card("mdip"),cls="grid-2"),"offwhite")

home += section("applications",intro("Industrial applications","Built around real engineering needs.","Target application areas for research translation and proposed pilots—not established customer deployments.")+applications_cards()+actions(link("Explore applications","applications.html")))
home += section("research",intro("Research & validation","Evidence remains the foundation.","Experimental metallurgy, published fatigue-data research and transparent development boundaries.")+evidence()+publication_list()+actions(btn("Research and evidence","research.html","dark-btn")),"offwhite")
home += section("milestones",intro("Startup ecosystem","Research translation milestones.","IndusDatum is an early-stage, founder-led venture progressing through research, technical development and ecosystem engagement.")+milestones())
home += section("founder",founder(),"offwhite")
home += section("contact",contact_cta(),"dark")
page("index.html","Materials Intelligence for Reliable Manufacturing","Research-driven venture developing traceable fatigue and manufacturing data infrastructure through FDIP and MDIP.",home)

# Platforms overview
platforms=subhero("Platforms","Engineering intelligence starts with evidence.","FDIP translates materials research into transparent fatigue-data analytics. MDIP adapts the data-governance foundation to manufacturing quality.",actions(btn("Explore FDIP","fdip.html"),btn("Explore MDIP","mdip.html","outline")),trace_visual())
platforms+=section("platforms",grid(platform_card("fdip"),platform_card("mdip"),cls="grid-2"))
platforms+=section("architecture",intro("Shared architecture","A foundation for trustworthy analysis.")+architecture(),"dark")
platforms+=section("maturity",intro("Platform maturity","Know what is available today.")+'''<div class="table-scroll"><table><thead><tr><th scope="col">Capability</th><th scope="col">FDIP</th><th scope="col">MDIP</th></tr></thead><tbody><tr><th scope="row">Data infrastructure</th><td>Research workflow documented</td><td>Implemented prototype backend</td></tr><tr><th scope="row">Interactive interface</th><td>Research demonstration; selected placeholders</td><td>Separate prototype demonstration</td></tr><tr><th scope="row">Statistics &amp; ML</th><td>Published research methods and route-aware assessment</td><td>Proposed SPC and scrap-risk analytics</td></tr><tr><th scope="row">Industrial validation</th><td>Not established</td><td>Not established</td></tr><tr><th scope="row">Production certification</th><td>Not claimed</td><td>Not claimed</td></tr></tbody></table></div>''')
platforms+=section("contact",contact_cta(),"dark")
page("platforms.html","Technology Platforms","Explore the FDIP fatigue research framework and the MDIP manufacturing data prototype.",platforms)

# FDIP
fdip=subhero("FDIP","Fatigue Data<br>Infrastructure Platform.","A research framework connecting experimental fatigue histories with processing, microstructure, material properties, cyclic response and reliability.",actions(btn("Open FDIP demo",FDIP_DEMO,ext=True),btn("Research repository",FDIP_RESEARCH,"outline",True)),'''<div class="subhero-panel"><div class="panel-top">Research software</div><h2>Process → Structure → Property → Performance</h2><p>Trace the provenance of each engineering observation.</p><div class="pspp-flow"><span>Processing</span><span>Structure</span><span>Property</span><span>Cyclic response</span><span>Fatigue performance</span></div></div>''')
fdip+=section("evidence",intro("Published research","A relational fatigue-data framework.","The research originated in doctoral Al 6063 experiments covering as-received, heat-treated, deep cryogenic treated and ECAP conditions.")+evidence()+actions(link("Read the published article",DOI,True)))
fdip+=section("methods",intro("Research workflow","From raw test histories to interpretable reliability.")+grid(mini("Data integrity","Identifier normalisation, relational linkage and stabilised cyclic descriptor extraction.","▦"),mini("Reliability analytics","Descriptive statistics, Weibull reliability and bootstrap uncertainty assessment.","∿"),mini("Machine learning","Route-aware Ridge regression assessment; random forest exploration documented separately.","↳")),"offwhite")
fdip+=section("demo",intro("Demonstration & limitations","Explore the interface, not a certified prediction service.")+'''<div class="split"><article class="detail-card"><h3>Available research evidence</h3><ul class="plain-list"><li>Published JMEP research article and supplementary reproducibility material.</li><li>PSPP-aligned relational workflows and fatigue descriptor analysis.</li><li>Route-aware model evaluation and reliability methods.</li></ul></article><article class="detail-card caution"><h3>Demonstration boundaries</h3><ul class="plain-list"><li>The public Streamlit UI includes demonstration logic and placeholder statistics/ML displays.</li><li>Not an industrial design-allowable database or production-grade prediction service.</li><li>Generalisation to new components and service environments requires independent validation.</li></ul></article></div>'''+actions(btn("Open interactive demo",FDIP_DEMO,"dark-btn",True),link("UI repository",FDIP_UI,True),link("Research reproducibility package",FDIP_RESEARCH,True)))
fdip+=section("research",intro("Experimental antecedent","Materials processing and fatigue research.")+f'''<div class="micrograph-panel"><figure><img src="assets/img/ecap-micrographs.webp" alt="Two labelled ECAP microstructure panels from the founder’s public research poster" width="119" height="180" loading="lazy"><figcaption>ECAP micrographs from the 2024 research poster, cropped to the original labelled panels.</figcaption></figure><div><h3>Aluminium 6063 processing routes</h3><p>Heat treatment, deep cryogenic treatment and equal-channel angular pressing were investigated through mechanical testing and microstructural characterisation. Experimental observations inform FDIP's data structure. They are not general design allowables.</p>{link("View original research poster",POSTER,True)}</div></div>''',"offwhite")
fdip+=section("contact",contact_cta(),"dark")
page("fdip.html","FDIP — Fatigue Data Infrastructure Platform","Traceable fatigue research, relational data, reliability analysis and machine learning with an explicitly limited Streamlit demonstration.",fdip)

# MDIP
mdip=subhero("MDIP","Manufacturing Data<br>Intelligence Platform.","A governed manufacturing-data foundation for material, batch, process and inspection evidence—designed to support quality decisions and future industrial intelligence.",actions(btn("Open MDIP demo",MDIP_DEMO,ext=True),btn("Public showcase",MDIP_PUBLIC,"outline",True)),'''<div class="subhero-panel"><div class="panel-top">Backend prototype</div><h2>One batch. Connected evidence.</h2><div class="pspp-flow"><span>Material lot</span><span>Batch / process</span><span>Inspection</span><span>Documents</span><span>Review / report</span></div></div>''')
mdip+=section("implemented",intro("Implemented foundation","Data readiness before predictive AI.","The documented prototype backend supports traceability across manufacturing workflows. Public-facing descriptions use the existing showcase; the private implementation remains controlled access.")+grid(mini("Ingestion &amp; validation","Structured CSV/XLSX mapping, preview, validation and controlled import.","▤"),mini("Record traceability","Batch-centred links to materials, process records, inspection and documents.","↳"),mini("Governance &amp; reporting","Role-aware access, audit history, review workflows and report-generation foundations.","✓")) )
mdip+=section("architecture",intro("Public technical architecture","A layered manufacturing intelligence framework.")+f'''<div class="diagram-grid"><div><h3>Present foundation</h3><p>Acquisition, workflow management and relational data governance provide the basis for future industrial analytics.</p><h3>Proposed intelligence layer</h3><p>Statistical process control, scrap-risk ML and evidence-grounded AI reasoning remain roadmap directions. They require permissioned manufacturing records and engineering validation.</p>{actions(link("Public architecture documentation",MDIP_PUBLIC,True),link("Open full diagram","assets/img/mdip-architecture.webp",True))}{note("The original public showcase diagram is conceptual; it depicts intended architectural scope, not a deployed factory system.")}</div><figure class="diagram-photo"><img src="assets/img/mdip-architecture.webp" alt="Public MDIP distributed manufacturing intelligence framework diagram" width="1264" height="1900" loading="lazy"><figcaption>Source: MDIP Research Showcase — conceptual framework.</figcaption></figure></div>''',"offwhite")
mdip+=section("scrap-risk",intro("Proposed industrial application","MDIP-SR: engineering-validated scrap-risk intelligence.","The initial proposed use case targets quality engineers in Tier-2 and Tier-3 automotive-component manufacturing MSMEs.")+'''<div class="split"><article class="detail-card"><h3>Planned bounded pilot</h3><ol class="plain-list"><li>One component family, process segment and recurring rejection category.</li><li>Permissioned historical records and engineer-confirmed labels.</li><li>Baseline comparison and chronological validation.</li><li>Review whether results support useful actions.</li></ol></article><article class="detail-card caution"><h3>What remains unvalidated</h3><ul class="plain-list"><li>Industrial integration and representative factory data.</li><li>Predictive performance, model robustness and root-cause identification.</li><li>Measured scrap reduction, production security and commercial deployment.</li><li>SPC and RAG/LLM features in the backend roadmap.</li></ul></article></div>'''+note("Controlled synthetic-data exploration is not proof of factory-level performance. No production certification, paid pilot or achieved scrap savings are claimed."))
mdip+=section("demo",intro("Interactive demonstration","Evaluate the workflow concept.")+actions(btn("Open MDIP demo",MDIP_DEMO,"dark-btn",True),link("Public research showcase",MDIP_PUBLIC,True))+note("The Streamlit demonstration is separate from the implemented backend. Technical access requests are considered individually; proprietary code and data are not published."),"offwhite")
mdip+=section("contact",contact_cta(),"dark")
page("mdip.html","MDIP — Manufacturing Data Intelligence Platform","Manufacturing data governance and traceability prototype, with proposed MDIP-SR scrap-risk intelligence and pending industrial validation.",mdip)

# Research
research=subhero("Research","Engineering research.<br>Transparent evidence.","IndusDatum draws on experimental metallurgy, fatigue testing, probabilistic reliability and machine learning. Research outputs are distinguished from demonstration logic and proposed industrial features.",actions(btn("Published FDIP article",DOI,ext=True),btn("Explore platforms","platforms.html","outline")))
research+=section("published",intro("Publications","Selected research and validation work.")+publication_list())
research+=section("fdip-evidence",intro("Research evidence","Traceable fatigue-data scale.")+evidence()+actions(link("Repository and reproducibility guidance",FDIP_RESEARCH,True)),"offwhite")
research+=section("experiment",intro("Experimental research","Al 6063: processing and cyclic performance.","The founder’s doctoral work explored heat treatment, deep cryogenic treatment and equal-channel angular pressing.")+f'''<div class="micrograph-panel"><figure><img src="assets/img/ecap-micrographs.webp" alt="ECAP 90 and ECAP 120 microstructure panels" width="119" height="180"><figcaption>Original labelled ECAP micrographs reproduced from the founder's public poster.</figcaption></figure><div><h3>Connecting microstructure and reliability</h3><p>Low-cycle fatigue, mechanical testing and microscopy informed research into processing–structure–property–performance relationships. These experiments motivate the structure of FDIP.</p>{link("Original research poster",POSTER,True)}<p class="note">Micrographs are experimental research imagery, not a manufacturing customer result. Quantitative values and test conditions should be interpreted through the underlying research.</p></div></div>''')
research+=section("discipline",intro("Validation discipline","How we distinguish evidence.")+grid(mini("Experimental","Physical fatigue testing and materials characterisation provide the research anchor.","∿"),mini("Expanded / synthetic","Expanded fatigue records and synthetic explorations are useful for method development but are not independent physical tests.","▦"),mini("Industrial validation","Permissioned factory records, prospective evaluation and engineer review are required for operational claims.","✓")),"offwhite")
research+=section("contact",contact_cta(),"dark")
page("research.html","Research & Validation","Publications, experimental metallurgy, FDIP data evidence, and clear research versus industrial validation boundaries.",research)

# Applications
applications=subhero("Applications","From research to<br>manufacturing needs.","Target areas for materials intelligence and traceable manufacturing evidence. These are intended applications, not customer deployments.",actions(btn("Discuss a pilot","contact.html"),btn("Explore platforms","platforms.html","outline")))
applications+=section("areas",intro("Application domains","Where traceable data can support engineering.")+applications_cards())
applications+=section("case",intro("Proposed pilot","Start small. Validate with engineers.","A proposed MDIP-SR pilot focuses on one component family, one production segment and one recurring rejection.")+'''<ol class="pilot-steps"><li><strong>Define</strong><p>Agree on one problem and an engineering success criterion.</p></li><li><strong>Link</strong><p>Build traceability between material, process and inspection records with permission.</p></li><li><strong>Evaluate</strong><p>Check label quality and compare a baseline against chronological holdout results.</p></li><li><strong>Review</strong><p>Assess practical usefulness with quality engineers before any operational use.</p></li></ol>'''+note("No signed pilot, production deployment or measured savings is established. Industrial validation would require partner consent and suitable records."),"offwhite")
applications+=section("use-cases",intro("Potential use cases","Two paths into engineering intelligence.")+grid('<article class="detail-card"><h3>Manufacturing quality</h3><p>Traceability, inspection evidence, batch histories and proposed quality analytics.</p>'+link("View MDIP","mdip.html")+'</article>','<article class="detail-card"><h3>Material reliability</h3><p>Testing histories, processing-route comparisons, fatigue reliability and research reproducibility.</p>'+link("View FDIP","fdip.html")+'</article>',cls="grid-2"))
applications+=section("contact",contact_cta(),"dark")
page("applications.html","Industrial Applications","Proposed industrial application areas for MSMEs, automotive components, quality management and fatigue reliability.",applications)

# About
about=subhero("About","Research-driven.<br>Engineering-first.","IndusDatum is a founder-led, research-stage industrial technology venture integrating materials informatics, fatigue engineering, machine learning and manufacturing data intelligence.",actions(btn("Meet the founder","#founder"),btn("Research","research.html","outline")))
about+=section("mission",intro("Our direction","Materials intelligence for reliable manufacturing.","Make engineering data easier to trace, interpret and use across materials research and manufacturing quality.")+grid(mini("Materials informatics","Capture processing, structure, properties and performance with provenance.","▦"),mini("Engineering-led AI","Use statistics and ML in transparent, validated workflows with human review.","∿"),mini("MSME digitisation","Focus on practical data readiness and traceability for industrial quality teams.","↳")))
about+=section("milestones",intro("Startup ecosystem","Engagement and milestones.")+milestones(),"offwhite")
about+=section("founder",founder())
about+=section("status",intro("Venture status","An independent early-stage initiative.")+'''<p class="lead">IndusDatum is not represented as legally incorporated, DPIIT-recognised, government-endorsed or commercially deployed. The team is founder-led and welcomes research and mentorship dialogue. FDIP and MDIP are research-stage technology initiatives, not certified industrial products.</p>''',"offwhite")
about+=section("contact",contact_cta(),"dark")
page("about.html","About IndusDatum","Learn about IndusDatum founder Dr. Sreearravind Mani, research philosophy, and startup ecosystem engagement.",about)

# Contact
contact=subhero("Contact","Let’s talk engineering.","For research collaboration, mentorship, technical enquiries and exploratory industrial pilots.",actions(btn("Email IndusDatum","mailto:"+EMAIL)))
contact+=section("enquiries",intro("Contact","Choose an enquiry area.","These links open your email client with an enquiry subject. No information is collected by this static website.")+grid(
    mini("Research collaboration","Fatigue, materials data, ML validation and reproducibility.","∿")+link("Email about research","mailto:"+EMAIL+"?subject=IndusDatum%20-%20Research%20collaboration"),
    mini("Industrial pilot","Discuss a bounded use case and a responsible data-sharing approach.","▦")+link("Email about a pilot","mailto:"+EMAIL+"?subject=IndusDatum%20-%20Industrial%20pilot"),
    mini("Mentorship &amp; technology","Startup mentorship, engineering review and technical enquiries.","↳")+link("Email about mentorship","mailto:"+EMAIL+"?subject=IndusDatum%20-%20Mentorship%20or%20technical%20enquiry"),cls="contact-grid"))
contact+=section("email",f'''<div class="contact-details"><div>{eyebrow("Direct contact")}<h2>Dr. Sreearravind M</h2><p>Founder &amp; Technology Lead · Tamil Nadu, India</p><p><a class="email-link" href="mailto:{EMAIL}">{EMAIL}</a></p>{actions(btn("Send email","mailto:"+EMAIL),'<button type="button" class="button outline" data-copy="'+EMAIL+'">Copy email</button>')}<p class="copy-status" aria-live="polite"></p></div><div><h3>Before sharing data</h3><p>Please do not send confidential factory files, private datasets or credentials in an initial enquiry. We can discuss permissions and scope first.</p>{link("Founder portfolio",PORTFOLIO,True)}</div></div>''',"dark")
page("contact.html","Contact","Contact IndusDatum for research collaboration, industrial pilots, mentorship and technical enquiries.",contact)

# Public discovery metadata. Deployment is intentionally held until review is approved.
files=["index.html","platforms.html","fdip.html","mdip.html","research.html","applications.html","about.html","contact.html"]
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE+('' if f=='index.html' else f)}</loc></url>\n" for f in files)+"</urlset>\n")
(OUT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+BASE+"sitemap.xml\n")
(OUT/".nojekyll").touch()
print(f"Generated {len(files)} pages in {OUT}")

