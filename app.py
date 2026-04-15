import streamlit as st
import plotly.graph_objects as go

# -----------------------------------------------------------------------------
# This Streamlit application presents an interactive summary of a market
# research report on next‑generation selective BCL‑2 inhibitors for InnoCare
# Pharma.  It was modeled after a previous dashboard built for the multilayer
# inductor market.  The goal is to deliver a polished, boardroom‑ready
# experience with dark/light themes, a simple login gate, slide‑style
# presentation mode and integrated charts.  All of the prose from the report
# is preserved verbatim in the chapter pages below.
#
# Note: This file deliberately avoids external dependencies such as matplotlib
# or reportlab which may not be present in the Streamlit Cloud environment.
# Plotly is used for interactive charts since it is preinstalled.
# -----------------------------------------------------------------------------

# Configure the page at runtime.  The boardroom dashboard uses a wide layout
# to maximise horizontal space for charts and text.  The default page title
# reflects the focus of this report.
st.set_page_config(
    layout="wide",
    page_title="Global Selective BCL‑2 Inhibitors Market (2025–2035)"
)

# ----------------------------------------------------------------------------
# Brand colours and theme helpers
# ----------------------------------------------------------------------------
BURGUNDY = "#5B0F2E"  # primary colour used for accents and header backgrounds
BG_LIGHT = "#F6F2F4"  # light background for non‑dark mode

# A helper for toggling dark/light mode.  Dark mode uses a dark background
# whereas light mode applies a subtle off‑white tone.  Plotly templates are
# updated accordingly.
dark_mode = st.sidebar.toggle("Dark Mode")
if dark_mode:
    background_colour = "#0E1117"
    text_colour = "white"
    plotly_template = "plotly_dark"
else:
    background_colour = BG_LIGHT
    text_colour = "#000000"
    plotly_template = "plotly_white"

# Apply the computed background and text colours globally via custom CSS.
st.markdown(
    f"""
    <style>
    body {{
        background-color: {background_colour};
        color: {text_colour};
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# Authentication: simple login gate
# ----------------------------------------------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    """Render the login form and authenticate the user."""
    st.markdown(
        f"""
        <div style="background:{BURGUNDY};padding:40px;border-radius:15px;
                    text-align:center;color:white;width:400px;margin:auto;margin-top:120px;">
            <h2>InnoCare Boardroom Access</h2>
            <p>Please enter your credentials to view the dashboard.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    # Use standard Streamlit inputs for name and password.  The password is
    # compared against a static string to keep the gate simple.
    user = st.text_input("Name")
    pwd = st.text_input("Password", type="password")
    if st.button("Enter"):
        if pwd == "SMR2026":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Incorrect password. Please try again.")

if not st.session_state.logged_in:
    login()
    st.stop()

# ----------------------------------------------------------------------------
# Report data structures for charts
# ----------------------------------------------------------------------------
# Market size by indication across three years.  These numbers are drawn
# directly from the report in section 4.  They are used to build a stacked
# bar chart so that users can visualise how each indication contributes to
# total revenue growth over the forecast period.  Units are millions of USD.
INDICATION_DATA = {
    "Year": [2025, 2030, 2035],
    "CLL/SLL": [2530.43, 4677.53, 7620.25],
    "MCL": [36.83, 83.70, 135.08],
    "AML": [214.35, 294.11, 407.25],
    "MDS": [34.26, 89.30, 167.06],
}

# Market revenue by region across the same three years.  This dataset drives a
# grouped bar chart used in the regional adoption page.  The report lists
# projected revenues for the United States, China, EU5 and the Rest of the
# World (ROW).
REGION_DATA = {
    "Year": [2025, 2030, 2035],
    "United States": [1802.09, 3263.15, 5151.18],
    "China": [48.17, 106.45, 147.12],
    "EU5": [756.92, 1401.40, 2283.62],
    "Rest of World": [208.68, 373.63, 747.71],
}

# Projected revenue for InnoCare Pharma's mesutoclax asset.  Section 21.1 of the
# report outlines how mesutoclax is expected to grow from zero sales in 2025
# to significant revenues by 2035.  These values are visualised in a line
# chart later in the dashboard.
MESUTOCLAX_REVENUE = {
    "Year": [2025, 2030, 2035],
    "Revenue": [0.0, 531.12, 1845.63],
}

# ----------------------------------------------------------------------------
# Chart helpers
# ----------------------------------------------------------------------------
def plot_indication_chart():
    """Render a stacked bar chart showing revenue by indication over time."""
    years = INDICATION_DATA["Year"]
    fig = go.Figure()
    # Stack each indication on top of the others
    fig.add_trace(
        go.Bar(name="CLL/SLL", x=years, y=INDICATION_DATA["CLL/SLL"]))
    fig.add_trace(
        go.Bar(name="MCL", x=years, y=INDICATION_DATA["MCL"]))
    fig.add_trace(
        go.Bar(name="AML", x=years, y=INDICATION_DATA["AML"]))
    fig.add_trace(
        go.Bar(name="MDS", x=years, y=INDICATION_DATA["MDS"]))
    fig.update_layout(
        barmode="stack",
        title="Market Revenue by Indication (USD M)",
        xaxis_title="Year",
        yaxis_title="Revenue (USD Millions)",
        template=plotly_template,
    )
    st.plotly_chart(fig, use_container_width=True)

def plot_region_chart():
    """Render a grouped bar chart showing revenue by region over time."""
    years = REGION_DATA["Year"]
    fig = go.Figure()
    fig.add_trace(
        go.Bar(name="United States", x=years, y=REGION_DATA["United States"]))
    fig.add_trace(
        go.Bar(name="China", x=years, y=REGION_DATA["China"]))
    fig.add_trace(
        go.Bar(name="EU5", x=years, y=REGION_DATA["EU5"]))
    fig.add_trace(
        go.Bar(name="Rest of World", x=years, y=REGION_DATA["Rest of World"]))
    fig.update_layout(
        barmode="group",
        title="Market Revenue by Region (USD M)",
        xaxis_title="Year",
        yaxis_title="Revenue (USD Millions)",
        template=plotly_template,
    )
    st.plotly_chart(fig, use_container_width=True)

def plot_mesutoclax_chart():
    """Render a line chart showing mesutoclax revenue growth over time."""
    fig = go.Figure(
        data=[
            go.Scatter(
                x=MESUTOCLAX_REVENUE["Year"],
                y=MESUTOCLAX_REVENUE["Revenue"],
                mode="lines+markers",
                name="Mesutoclax",
            )
        ]
    )
    fig.update_layout(
        title="Mesutoclax Projected Revenue (USD M)",
        xaxis_title="Year",
        yaxis_title="Revenue (USD Millions)",
        template=plotly_template,
    )
    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------------------------
# Report content for each chapter.  The keys of this dictionary correspond to
# navigation entries displayed in the sidebar.  Each value is a raw HTML
# string containing the full text of the corresponding report section.  To
# preserve the original narrative, all paragraphs and subheadings from the
# report are included without alteration.
# ----------------------------------------------------------------------------
CHAPTERS = {
    "1. Introduction and Strategic Context": """
<h2>1. Introduction and Strategic Context</h2>
<p>The pharmaceutical industry is currently witnessing a transformative era in the treatment of hematologic malignancies, characterized by the displacement of traditional cytotoxic chemotherapies by highly targeted, mechanism-based interventions. At the forefront of this evolution is the apoptosis pathway, specifically the therapeutic modulation of the B-cell lymphoma-2 (BCL-2) protein.<sup>1</sup> BCL-2 is a critical pro-survival protein that prevents programmed cell death in cancer cells, particularly in B-cell lineages. The first-generation selective BCL-2 inhibitor, venetoclax, has already redefined the standard of care in chronic lymphocytic leukemia (CLL) and acute myeloid leukemia (AML), demonstrating the profound commercial and clinical potential of this class.<sup>1</sup></p>
<p>As the market enters 2025, the competitive landscape is shifting from a single-product monopoly toward a sophisticated competitive oligopoly. The emergence of next-generation BCL-2 inhibitors—including InnoCare Pharma’s mesutoclax (ICP-248), BeOne’s sonrotoclax (BGB-11417), and Ascentage Pharma’s lisaftoclax (APG-2575)—signals a new phase of market maturity.<sup>1</sup> These challengers are designed to improve upon the first-generation benchmark by offering superior potency, greater selectivity over BCL-xL (thereby reducing hematologic toxicity), and more predictable pharmacokinetic profiles that may simplify or eliminate the complex dose-escalation schedules currently required to mitigate Tumor Lysis Syndrome (TLS).<sup>2</sup></p>
<p>For InnoCare Pharma, the strategic imperative centers on navigating the “displacement dynamics” of a market where venetoclax is deeply entrenched. The objective is not merely to offer a “me-too” alternative but to establish mesutoclax as a best-in-class asset through superior combination regimens, specifically by leveraging InnoCare’s proprietary BTK inhibitor, orelabrutinib, to create a unified, client-controlled fixed-duration therapy.<sup>1</sup> The forecast period of 2025–2035 represents a critical window where these next-generation agents will either displace the incumbent or expand the class into earlier lines of therapy and additional indications like mantle cell lymphoma (MCL) and higher-risk myelodysplastic syndromes (MDS).<sup>1</sup></p>
""",
    "2. Market Segmentation and Forecast Scope": """
<h2>2. Market Segmentation and Forecast Scope</h2>
<p>The structural architecture of this market research report is built upon a rigorous definition of the selective BCL-2 inhibitor space. The core market is strictly confined to small-molecule BH3 mimetics that demonstrate high selectivity for BCL-2, as this specificity is the primary driver of the favorable safety profile required for combination use.<sup>1</sup> While dual BCL-2/BCL-xL inhibitors and MCL-1 inhibitors are biologically related, they are excluded from the core market sizing due to their distinct toxicity profiles—most notably the dose-limiting thrombocytopenia associated with BCL-xL inhibition and the cardiac safety signals observed with early MCL-1 candidates.<sup>1</sup></p>
<p>The segmentation depth follows a multi-dimensional framework to ensure boardroom-grade precision. Geographically, the market is segmented into the United States, China, EU5 (France, Germany, Italy, Spain, and the UK), and the Rest of the World (ROW).<sup>1</sup> China is analyzed as a distinct strategic entity because its launch timelines, domestic competitive density, and unique reimbursement mechanisms, such as the National Reimbursement Drug List (NRDL), create a commercial environment that differs materially from the Western markets.<sup>1</sup></p>
<p>Indications are categorized by their commercial proof-points and developmental risk. CLL/SLL remains the anchor indication, driving over 90% of class value through 2035.<sup>1</sup> MCL is identified as a high-value niche for displacement, particularly in the relapsed/refractory setting after BTK inhibitor failure.<sup>1</sup> In the myeloid space, AML is the most established expansion indication, while higher-risk MDS is treated with greater strategic caution following the clinical setbacks of the first-generation class in the VERONA trial.<sup>1</sup></p>
""",
    "3. Core Market Overview": """
<h2>3. Core Market Overview</h2>
<p>The selective BCL-2 inhibitor market in 2025 is valued at approximately $2.82 billion, a figure that is predominantly attributed to the global sales of venetoclax.<sup>1</sup> The primary mechanism of these agents involves binding to the hydrophobic BH3-binding groove of the BCL-2 protein, which displaces pro-apoptotic proteins like BIM and BAX, ultimately leading to mitochondrial outer membrane permeabilization and the execution of programmed cell death.<sup>2</sup> This mechanism has proven remarkably effective in lymphoid malignancies, where cancer cells are often “primed” for apoptosis but held in check by the overexpression of BCL-2.<sup>1</sup></p>
<p>Despite the success of the first-generation inhibitor, the current market overview reveals significant operational friction. The administration of venetoclax in CLL requires a mandatory five-week dose ramp-up and intensive laboratory monitoring to prevent TLS, a metabolic emergency caused by the rapid destruction of cancer cells.<sup>1</sup> This complexity has historically limited the use of BCL-2 inhibitors in the community oncology setting, where simpler continuous therapies like BTK inhibitors have maintained dominance.<sup>1</sup></p>
<p>The next-generation market is defined by the quest for “convenience and safety”.<sup>1</sup> Agents like mesutoclax and sonrotoclax are being developed with pharmacokinetic properties that may allow for more rapid dosing or even outpatient initiation without the same intensive monitoring requirements.<sup>2</sup> This shift is essential for expanding the class penetration from the 30–40% range in 2025 to a projected 60–70% in lymphoid indications by 2035.<sup>1</sup></p>
""",
    "4. Market Size and Growth Insights": """
<h2>4. Market Size and Growth Insights</h2>
<p>The global BCL-2 inhibitor market is projected to reach $5.14 billion by 2030 and expand further to $8.33 billion by 2035.<sup>1</sup> This represents a robust long-term growth trajectory driven by the expansion of the addressable patient pool and the successful launch of next-generation challengers. The CLL/SLL segment will remain the dominant engine of growth, increasing from $2.53 billion in 2025 to $7.62 billion by 2035.<sup>1</sup> This growth is fueled not only by the rising incidence of CLL in aging populations but also by the shift in clinical practice from continuous monotherapy toward more intensive, fixed-duration combination regimens in the frontline setting.<sup>6</sup></p>
<p>The growth insights also highlight a critical transition in the 2029–2031 period. During this window, the entry of sonrotoclax and mesutoclax in the US and EU5 will coincide with the potential plateauing of first-generation revenue.<sup>1</sup> As venetoclax faces patent expiration and the arrival of generic alternatives, the market value will increasingly migrate toward branded next-generation assets that can justify their premium pricing through superior combination labels and improved safety profiles.<sup>1</sup></p>
<p>The following table summarises the total market revenue by indication.  All values are in millions of USD and cover the forecast period 2025–2035.</p>
<table>
  <thead>
    <tr>
      <th>Indication</th>
      <th>2025</th>
      <th>2030</th>
      <th>2035</th>
      <th>CAGR (2025–35)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>CLL/SLL</td><td>2,530.43</td><td>4,677.53</td><td>7,620.25</td><td>11.65%</td></tr>
    <tr><td>MCL</td><td>36.83</td><td>83.70</td><td>135.08</td><td>13.89%</td></tr>
    <tr><td>AML</td><td>214.35</td><td>294.11</td><td>407.25</td><td>6.62%</td></tr>
    <tr><td>MDS</td><td>34.26</td><td>89.30</td><td>167.06</td><td>17.16%</td></tr>
    <tr><td><strong>Global Total</strong></td><td><strong>2,815.87</strong></td><td><strong>5,144.63</strong></td><td><strong>8,329.63</strong></td><td><strong>11.45%</strong></td></tr>
  </tbody>
</table>
""",
    "5. Key Market Drivers": """
<h2>5. Key Market Drivers</h2>
<p>The primary driver of the BCL-2 market’s upward trajectory is the regulatory validation and rapid adoption of fixed-duration, all-oral combination regimens.<sup>1</sup> In February 2026, the FDA’s approval of the doublet consisting of acalabrutinib and venetoclax marked a watershed moment, establishing the first 100% oral, time-limited regimen for previously untreated CLL patients.<sup>1</sup> This trend is strategically favorable for InnoCare, as it validates the commercial logic of combining a BTK inhibitor with a BCL-2 inhibitor to achieve deeper remissions while allowing patients the benefit of a treatment-free interval.<sup>1</sup></p>
<p>A second critical driver is the move toward undetectable minimal residual disease (uMRD) as a surrogate for clinical benefit and a guide for treatment cessation.<sup>11</sup> Clinical evidence from trials like SEQUOIA and SYMPATICO has demonstrated that BTKi+BCL2 combinations can drive uMRD rates significantly higher than BCL-2 monotherapy or BCL-2 combined with anti-CD20 antibodies.<sup>13</sup> For payers and clinicians, the ability to stop therapy once a patient reaches uMRD represents a “functional cure” model that reduces the long-term toxicity and financial burden of chronic treatment.<sup>1</sup></p>
<p>Finally, the increasing incidence of hematologic malignancies due to the global geriatric population shift ensures a growing volume of eligible patients.<sup>15</sup> As diagnosis rates improve in regions like China and the ROW, the addressable patient pool for BCL-2 inhibitors is expected to expand from roughly 230,000 addressable patients in 2025 to over 290,000 by 2035 across the four core indications.<sup>1</sup></p>
""",
    "6. Market Challenges and Restraints": """
<h2>6. Market Challenges and Restraints</h2>
<p>Despite the optimistic growth outlook, the market faces significant operational and clinical restraints. The risk of TLS remains the most formidable barrier to the broad adoption of the BCL-2 class.<sup>4</sup> Even with next-generation assets, the memory of severe TLS events in early venetoclax trials continues to influence physician prescribing behaviour, particularly in the community setting where the nursing and laboratory infrastructure for intensive monitoring may be less robust.<sup>1</sup> Any safety signal involving fatal TLS or grade 3/4 neutropenia in the pivotal trials for mesutoclax or sonrotoclax could lead to restrictive labelling and significantly slower uptake.<sup>1</sup></p>
<p>Furthermore, the failure of the Phase III VERONA trial in MDS has introduced a layer of scepticism regarding the translatability of BCL-2 success from AML to MDS.<sup>1</sup> In MDS, the pathophysiology is characterized by a higher degree of clonal complexity and a potentially different reliance on BCL-2 for survival compared to AML blasts.<sup>1</sup> This failure stymies the “class expansion” narrative and suggests that next-generation inhibitors will need to provide much more compelling overall survival (OS) data to secure favourable reimbursement and guideline positioning in the MDS space.<sup>1</sup></p>
<p>Economic restraints are also intensifying. In the United States, the implementation of the Inflation Reduction Act (IRA) allows for government price negotiations on high-spend Medicare drugs, which could impact the long-term revenue potential of BCL-2 inhibitors that have been on the market for extended periods.<sup>10</sup> In Europe, the stringent requirements of health technology assessments (HTA) mean that incremental improvements in safety or convenience may not be sufficient to secure premium pricing unless accompanied by superior progression-free survival (PFS) or OS compared to the first-generation benchmark.<sup>1</sup></p>
""",
    "7. Market Trends and Innovations": """
<h2>7. Market Trends and Innovations</h2>
<p>A defining trend for the next decade is the “China-led” registrational acceleration for domestic hematology assets.<sup>1</sup> Innovative Chinese biotechs are now competing directly with multinational corporations by utilizing China’s Breakthrough Therapy Designation (BTD) to fast-track approvals.<sup>1</sup> Mesutoclax, for instance, was the first BCL-2 inhibitor to receive BTD in China for BTKi-treated relapsed/refractory MCL, illustrating how local regulatory support can provide a significant time-to-market advantage.<sup>1</sup> This trend is not isolated; Ascentage’s lisaftoclax achieved a July 2025 approval in China, further establishing a domestic “proof of concept” for next-gen BCL-2 inhibitors.<sup>1</sup></p>
<p>Technological innovation is moving beyond simple small-molecule inhibition toward targeted protein degradation. BCL-2 degraders, such as PROTACs (Proteolysis-Targeting Chimeras), are in early clinical development.<sup>19</sup> These agents work by recruiting the cell’s own waste disposal machinery to eliminate the BCL-2 protein entirely, rather than just blocking its active site.<sup>19</sup> This has the potential to overcome point mutations in the BCL-2 protein—such as the G101V mutation—that frequently cause resistance to traditional BH3 mimetics like venetoclax.<sup>1</sup></p>
<p>Additionally, the development of “mutation-blind” inhibitors is gaining traction. As patients are treated with BCL-2 inhibitors in earlier lines, the emergence of resistant clones becomes a major clinical challenge.<sup>1</sup> Innovation is currently focused on finding molecules that can bind to alternative pockets of the BCL-2 protein or that target the upregulation of compensatory pro-survival proteins like MCL-1 or BCL-xL, which often co-emerge as resistance mechanisms.<sup>1</sup></p>
""",
    "8. Competitive Intelligence and Benchmarking": """
<h2>8. Competitive Intelligence and Benchmarking</h2>
<p>The competitive environment for selective BCL-2 inhibitors is increasingly crowded, necessitating a granular benchmarking approach. Venetoclax remains the established benchmark, possessing a formidable head-start in clinical validation, label breadth, and physician mindshare.<sup>1</sup> However, its “Convenience” and “Safety” scores are relatively low due to the five-week titration requirement and the known risk of TLS.<sup>1</sup></p>
<p>Next-generation challengers like mesutoclax and sonrotoclax are positioned specifically to exploit these vulnerabilities. Sonrotoclax is currently the most visible global competitor, pursuing a superiority strategy in frontline CLL via the CELESTIAL-TNCLL Phase III trial.<sup>14</sup> Meanwhile, mesutoclax distinguishes itself through its exceptional “Combination Fit,” particularly when paired with orelabrutinib.<sup>1</sup> The ability of InnoCare to own both components of the doublet allows for optimized dose levels and a cohesive commercial narrative that can be tailored to specific regional needs.<sup>1</sup></p>
<p>The following table summarises a high-level competitive comparison across several product characteristics.</p>
<table>
  <thead>
    <tr>
      <th>Parameter</th>
      <th>Venetoclax</th>
      <th>Mesutoclax</th>
      <th>Sonrotoclax</th>
      <th>Lisaftoclax</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Target Selectivity</td><td>High</td><td>Very High</td><td>Very High</td><td>High</td></tr>
    <tr><td>Dose Ramp‑up</td><td>5 Weeks</td><td>Potential 1–2 Weeks</td><td>Simplified</td><td>Rapid</td></tr>
    <tr><td>Primary Advantage</td><td>Established</td><td>Combination Control</td><td>Global Scale</td><td>First China Next‑Gen</td></tr>
    <tr><td>Weakness</td><td>TLS Complexity</td><td>US Timing</td><td>Backbone Dependence</td><td>Less Global Data</td></tr>
    <tr><td>Status (2025)</td><td>Approved</td><td>Phase III</td><td>NDA Submission</td><td>China Approved</td></tr>
  </tbody>
</table>
""",
    "9. Key Companies With Market-Leading Assets": """
<h2>9. Key Companies With Market-Leading Assets</h2>
<p>AbbVie, in partnership with Roche/Genentech, continues to be the dominant force in the BCL-2 market, managing venetoclax as a multi-billion dollar franchise.<sup>1</sup> Their strategic focus has shifted toward defending their market share through lifecycle management, including all-oral label expansions and investigation into new indications like multiple myeloma.<sup>2</sup> AbbVie’s extensive commercial network and established access in the US and EU5 provide a massive barrier to entry for any new competitor.<sup>1</sup></p>
<p>Ascentage Pharma has emerged as a major player in the China market, having successfully commercialized lisaftoclax for CLL.<sup>18</sup> With nine global registrational trials ongoing, Ascentage is the first China-origin biotech to demonstrate that a second selective BCL-2 inhibitor can achieve commercial viability, reporting $10.1 million in sales in just the first five months of its China launch.<sup>1</sup> BeOne Medicines, utilizing the development engine formerly associated with BeiGene, is positioning sonrotoclax as a global “best-in-class” agent, leveraging the multi-regional success of the BTK inhibitor zanubrutinib to pull its BCL-2 asset into global dominance.<sup>14</sup></p>
""",
    "10. Emerging Players and Disruptive Start-ups": """
<h2>10. Emerging Players and Disruptive Start-ups</h2>
<p>The apoptosis market is also seeing disruption from players targeting solid tumors and resistant hematologic clones. AstraZeneca’s AZD0466 is an innovative dendrimer-conjugated BCL-2/BCL-xL inhibitor that aims to deliver potent apoptosis-inducing therapy while sparing platelets from BCL-xL-mediated destruction.<sup>1</sup> If successful, this could expand the class into solid tumor indications where BCL-2 inhibitors have historically struggled.<sup>2</sup></p>
<p>Newave Pharmaceutical is another player to watch, with assets like LP-118 and LP-108 designed to be “mutation-blind” inhibitors.<sup>2</sup> These compounds could carve out a significant second-line niche by treating patients who have progressed on either venetoclax or next-generation inhibitors.<sup>1</sup> Additionally, the rise of reversible BTK inhibitors like Eli Lilly’s Jaypirca (pirtobrutinib) creates a complex sequencing dynamic; mesutoclax must be positioned either before, after, or in combination with these agents to maintain its relevance in the relapsed/refractory setting.<sup>5</sup></p>
""",
    "11. Regional Landscape and Adoption Outlook": """
<h2>11. Regional Landscape and Adoption Outlook</h2>
<p>The global distribution of BCL-2 value is highly uneven, with the United States remaining the largest and most profitable region. The US market reached an estimated $1.8 billion in 2025 and is projected to exceed $5.1 billion by 2035.<sup>1</sup> This dominance is driven by high per-patient pricing and a rapid adoption curve for frontline combination regimens.<sup>1</sup></p>
<p><strong>United States:</strong> In the US, the market is primarily volume-driven in the older adult population where intensive chemotherapy is not an option.<sup>2</sup> The success of next-gen entrants will depend on their ability to secure a “first-line” label, as the majority of BCL-2 value is increasingly front-loaded in the treatment journey.<sup>1</sup> The realised net price for next-generation assets in the US is projected to be around $130,000 to $140,000 per year at launch, significantly higher than the eroding net price of venetoclax, which is expected to fall toward $51,000 by 2035.<sup>1</sup></p>
<p><strong>China:</strong> China represents the most dynamic regional opportunity. While the total revenue is lower than in the US—projected at $147.1 million by 2035—the growth rate is accelerated by the rapid integration of domestic assets into the NRDL.<sup>1</sup> China has already seen a shift away from a venetoclax monopoly, with lisaftoclax capturing 15% of the selective BCL-2 class share within months of its 2025 launch.<sup>1</sup> For mesutoclax, the China market is the primary “launch wedge,” with revenue expected to begin in 2027 and reach $51 million by 2035.<sup>1</sup></p>
<p><strong>EU5 and ROW:</strong> The EU5 market is characterized by moderate growth and significant pricing pressure. Total revenue is projected to reach $2.28 billion by 2035.<sup>1</sup> Adoption in Europe is highly sensitive to HTA decisions; for example, the “Service Médical Rendu” (SMR) in France will determine the level of reimbursement based on whether the drug offers a “major” or “minor” clinical advance over existing standards.<sup>16</sup> The Rest of World (ROW) segment, reaching $747 million by 2035, is driven by the improving diagnostic rates and expanding healthcare infrastructure in Southeast Asia and Latin America.<sup>6</sup></p>
<p>The following table summarises the regional market revenue projections (USD Millions).</p>
<table>
  <thead>
    <tr>
      <th>Region</th>
      <th>2025</th>
      <th>2030</th>
      <th>2035</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>United States</td><td>1,802.09</td><td>3,263.15</td><td>5,151.18</td></tr>
    <tr><td>China</td><td>48.17</td><td>106.45</td><td>147.12</td></tr>
    <tr><td>EU5</td><td>756.92</td><td>1,401.40</td><td>2,283.62</td></tr>
    <tr><td>Rest of World</td><td>208.68</td><td>373.63</td><td>747.71</td></tr>
    <tr><td><strong>Global Total</strong></td><td><strong>2,815.87</strong></td><td><strong>5,144.63</strong></td><td><strong>8,329.63</strong></td></tr>
  </tbody>
</table>
""",
    "12. End-User Dynamics and Use Case": """
<h2>12. End-User Dynamics and Use Case</h2>
<p>The primary end-users for BCL-2 inhibitors are hematologists-oncologists operating within specialty cancer centres and academic medical institutions.<sup>10</sup> These facilities have the necessary infrastructure to manage the “ramp-up” phase of BCL-2 therapy, which involves frequent blood draws and potential inpatient admission for high-risk TLS patients.<sup>10</sup></p>
<p>However, a major shift in “use case” is occurring. Clinical trial designs for mesutoclax and sonrotoclax are increasingly prioritising outpatient administration.<sup>1</sup> By demonstrating that next-generation inhibitors have a more predictable “first-dose” safety profile, manufacturers hope to move these agents into the community oncology setting, where over 60% of US cancer patients receive treatment.<sup>10</sup> This transition is essential for maximising volume, as many community oncologists currently refer their complex BCL-2 patients to academic centres, often losing control of the patient’s long-term care.<sup>10</sup></p>
<p>In indications like AML, the use case is defined by the “unfit” patient—typically defined as age 75+ or with comorbidities that preclude intensive induction chemotherapy.<sup>2</sup> In this setting, the BCL-2 inhibitor + HMA doublet has become the backbone of care, displacing older, less effective monotherapies.<sup>2</sup> For mesutoclax, proving a better hematologic toxicity profile (e.g., lower rates of grade 3/4 neutropenia) in this fragile population is a major opportunity for displacement.<sup>1</sup></p>
""",
    "13. R&D and Technological Innovation Pipeline": """
<h2>13. R&D and Technological Innovation Pipeline</h2>
<p>The R&D pipeline is currently dominated by two themes: triplet combinations and “mutation-blind” inhibitors. Triplets—the combination of a BTK inhibitor, a BCL-2 inhibitor, and an anti-CD20 antibody—aim to maximise the depth of remission.<sup>14</sup> Trials like CELESTIAL are evaluating whether these three-drug combinations can drive uMRD rates so high that the vast majority of patients can stop therapy after 12 months and remain in remission for five or more years.<sup>14</sup></p>
<p>For InnoCare, the R&D innovation focuses on the synergy between orelabrutinib and mesutoclax. The company is exploring whether the specific pharmacokinetic profile of orelabrutinib (which achieves 100% BTK occupancy with once-daily dosing) allows for a more potent “priming” effect, making the subsequent BCL-2 inhibition more effective.<sup>1</sup></p>
<p>Resistance biology is also driving the next wave of innovation. Research into the upregulation of MCL-1 as a bypass mechanism in venetoclax-resistant AML has led to the development of early-stage selective MCL-1 inhibitors.<sup>1</sup> While these are not yet ready for the core market, their development as “rescue” combinations for mesutoclax is a high-priority strategic area.<sup>1</sup></p>
""",
    "14. Clinical Trial and Regulatory Landscape": """
<h2>14. Clinical Trial and Regulatory Landscape</h2>
<p>The clinical trial landscape for selective BCL-2 inhibitors is characterized by an unprecedented level of head-to-head activity. Sonrotoclax is currently involved in the global CELESTIAL Phase III program, which includes a superiority arm against a venetoclax-based regimen.<sup>14</sup> This trial is crucial because it aims to provide the definitive “evidence-based” justification for displacing the first-generation class globally.<sup>14</sup></p>
<p>InnoCare has achieved significant regulatory momentum in China. The registrational Phase III study of mesutoclax plus orelabrutinib in 1L CLL/SLL completed patient enrollment in just 10 months, demonstrating both investigator enthusiasm and a high unmet need for domestic innovative regimens.<sup>1</sup> In the US, the regulatory path is more traditional; the FDA’s clearance of an IND for mesutoclax in AML/MDS allows for global expansion, but full approval will likely require randomised data showing a clear benefit in PFS or OS compared to venetoclax + AZA.<sup>4</sup></p>
<p>The regulatory environment is also becoming more demanding regarding “long-term safety.” As BCL-2 inhibitors move into the frontline, regulators like the FDA and EMA are increasingly concerned about secondary malignancies and long-term hematologic suppression.<sup>10</sup> This places a high burden on manufacturers to provide robust five-year follow-up data as part of their post-marketing commitments.<sup>10</sup></p>
<p>The table below outlines key ongoing clinical programmes, their indication, phase and strategic importance.</p>
<table>
  <thead>
    <tr>
      <th>Program</th><th>Indication</th><th>Phase</th><th>Strategic Importance</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>CELESTIAL‑TNCLL</td><td>1L CLL</td><td>III</td><td>Aims for global superiority over VEN.<sup>14</sup></td></tr>
    <tr><td>GLORA‑2</td><td>1L CLL</td><td>III</td><td>Primary global 1L challenger for Lisaftoclax.<sup>18</sup></td></tr>
    <tr><td>InnoCare MCL Ph II</td><td>r/r MCL</td><td>II/Registrational</td><td>Exploits China BTD for faster launch.<sup>1</sup></td></tr>
    <tr><td>InnoCare CLL Ph III</td><td>1L CLL</td><td>III</td><td>Foundation of mesutoclax 1L China revenue.<sup>12</sup></td></tr>
  </tbody>
</table>
""",
    "15. Pipeline and Competitive Landscape (2030–2035)": """
<h2>15. Pipeline and Competitive Landscape (2030–2035)</h2>
<p>By the decade's end, the BCL-2 landscape will transition from a benchmark-led market to a competitive oligopoly.<sup>1</sup> Venetoclax revenue is expected to plateau at approximately $2.82 billion in 2030 and then decline to $2.29 billion by 2035 as next-generation inhibitors successfully displace its share in the frontline setting.<sup>1</sup></p>
<p>The competitive dynamics will be dominated by two players: sonrotoclax and mesutoclax. Sonrotoclax is projected to be the market leader among branded next-gen entrants, reaching $3.07 billion by 2035, supported by its early global registrational strategy and partnership-driven scale.<sup>1</sup> Mesutoclax is forecast to capture $1.85 billion in global revenue by 2035, representing a 22.2% share of the total selective BCL-2 market.<sup>1</sup> The competitive “moat” for mesutoclax will be its dominance in the BTKi-refractory MCL segment and its performance in the China market, where it is expected to capture nearly 35% of the BCL-2 class revenue.<sup>1</sup></p>
<p>Lisaftoclax, while an early mover, is expected to maintain a steady revenue stream of approximately $1.12 billion by 2035.<sup>1</sup> Its position is bolstered by its broad development across both lymphoid and myeloid malignancies, including its status as the first domestic BCL-2 inhibitor approved in China.<sup>18</sup></p>
""",
    "16. Recent Developments, Opportunities, and Restraints": """
<h2>16. Recent Developments, Opportunities, and Restraints</h2>
<p>The most significant recent development for mesutoclax was the release of its ASH 2025 clinical data. In relapsed/refractory MCL, mesutoclax monotherapy demonstrated an ORR of 87.5% and a CRR of 46.9%, with no DLTs or TLS events observed across the 50–150 mg dose range.<sup>4</sup> This safety profile is particularly compelling as it suggests that mesutoclax could be initiated with a much simpler ramp-up than venetoclax, addressing one of the major restraints for the class.<sup>1</sup></p>
<p>Another critical opportunity lies in the “AML expansion wedge.” In treatment-naïve AML, the combination of mesutoclax and azacitidine achieved a composite CR rate of 92%, with 82.6% of patients achieving uMRD.<sup>4</sup> Crucially, the 90-day mortality rate was 0%, compared to historical rates of ~20% with venetoclax, providing a powerful differentiator for hospital-based adoption.<sup>4</sup></p>
<p>However, the “MDS restraint” continues to loom large. The failure of the VERONA trial has cooled investor and clinical expectations for BCL-2 in MDS.<sup>1</sup> To succeed here, mesutoclax will need to demonstrate that its superior selectivity and potency translate into an OS benefit that the first-generation class could not achieve.<sup>1</sup></p>
""",
    "17. Investment and Future Outlook": """
<h2>17. Investment and Future Outlook</h2>
<p>The investment outlook for the BCL-2 class remains strong, driven by the shift toward high-value, fixed-duration regimens. InnoCare Pharma’s achievement of its first annual profit in 2025 (RMB 644 million) is a major milestone, providing the financial stability required to fund multinational registrational trials for mesutoclax.<sup>25</sup> Strategic business development deals, such as the $2 billion collaboration with Zenas for the autoimmune pipeline, further de-risk the company’s broader oncology goals by ensuring a diversified revenue stream.<sup>5</sup></p>
<p>The future outlook for 2035 is one of “curative intent.” As BCL-2 inhibitors are used earlier and more aggressively in combination with next-gen BTK inhibitors and bispecific antibodies, the definition of treatment success in CLL will shift from long-term survival to total disease eradication.<sup>5</sup> The potential for mesutoclax to become a cornerstone of these “triple-combination” regimens represents its ultimate long-term value driver.<sup>1</sup></p>
""",
    "18. Evolving Landscape: Beyond BCL-2 Selectivity": """
<h2>18. Evolving Landscape: Beyond BCL-2 Selectivity</h2>
<p>As the selective BCL-2 inhibitor market matures, the next frontier will be managing the complexity of the broader apoptosis pathway. Myeloid cells frequently adapt to BCL-2 inhibition by upregulating other pro-survival proteins, most notably MCL-1 and BCL-xL.<sup>1</sup> While this report focuses on BCL-2-selective agents, the commercial long-term viability of the class is dependent on the development of “next-line” rescue therapies.<sup>1</sup></p>
<p>Furthermore, the rise of bispecific antibodies (e.g., epcoritamab) and CAR-T therapies in B-cell malignancies creates a “competitive ceiling” for BCL-2 inhibitors.<sup>7</sup> If immunotherapy can provide deeper, more durable remissions than small-molecule doublets, the use of BCL-2 inhibitors may eventually be confined to specific high-risk populations or as a “pre-conditioning” tool to reduce tumour burden before CAR-T administration.<sup>7</sup></p>
""",
    "19. Market Outlook: US, Europe, and Asia-Pacific": """
<h2>19. Market Outlook: US, Europe, and Asia-Pacific</h2>
<p>The global market outlook is characterized by divergent regional CAGRs. The US will maintain the highest absolute value but lower growth rates as the market reaches saturation.<sup>11</sup> Europe will see steady adoption supported by the increasing number of “unfit” elderly patients.<sup>10</sup> Asia-Pacific, led by China, will exhibit the fastest growth, as domestic innovative drug approvals outpace global averages.<sup>10</sup></p>
<p>The table below summarises the CAGR by region and highlights the strategic focus for each.</p>
<table>
  <thead>
    <tr><th>Region</th><th>2025–2035 CAGR</th><th>Strategic Focus</th></tr>
  </thead>
  <tbody>
    <tr><td>United States</td><td>11.08%</td><td>Superior frontline labels &amp; outpatient safety.<sup>11</sup></td></tr>
    <tr><td>China</td><td>11.81%</td><td>NRDL inclusion &amp; domestic regimen control.<sup>1</sup></td></tr>
    <tr><td>EU5</td><td>11.68%</td><td>HTA-supported fixed-duration value play.<sup>16</sup></td></tr>
    <tr><td>Rest of World</td><td>13.62%</td><td>Diagnosis rate expansion &amp; leukemia awareness.<sup>10</sup></td></tr>
  </tbody>
</table>
""",
    "20. Strategic Landscape: M&A, Partnerships, and Collaborations": """
<h2>20. Strategic Landscape: M&A, Partnerships, and Collaborations</h2>
<p>Globalization is the dominant theme of the strategic landscape. China-origin biotechs like InnoCare and Ascentage are no longer content with domestic leadership; they are actively seeking global partnerships to navigate the US and EU regulatory environments.<sup>5</sup> InnoCare’s collaborations with Zenas and Prolium are symptomatic of a broader trend where regional biotechs provide the innovation, while global partners provide the clinical and commercial “heavy lifting” in Western markets.<sup>5</sup></p>
<p>Consolidation is also likely. Large pharmaceutical companies with established hematology franchises but aging pipelines (e.g., Gilead, Eli Lilly) are viewed as potential acquirers of next-generation BCL-2 assets.<sup>2</sup> The acquisition of a “cleaner” or more potent BCL-2 inhibitor would allow these companies to offer complete internal doublets (BTKi + BCL2), replicating the strategic advantage currently held by InnoCare.<sup>1</sup></p>
""",
    "21. Strategic Recommendations for Industry Leadership": """
<h2>21. Strategic Recommendations for Industry Leadership</h2>
<p>For InnoCare Pharma to secure a position of industry leadership in the BCL-2 market, four strategic imperatives are recommended.</p>
<p><strong>First</strong>, the company must maximise its “China first-mover” advantage in BTKi-refractory MCL. This is a high-unmet-need population where mesutoclax can establish a premium reputation and build “real-world evidence” that can be used to support its global expansion.<sup>4</sup></p>
<p><strong>Second</strong>, the “all-oral, client-controlled doublet” should be the central marketing pillar. InnoCare should emphasise that its control over both mesutoclax and orelabrutinib allows for a more unified treatment experience and potentially a more attractive “bundled” price point for hospital systems and payers compared to regimens that require sourcing from two different manufacturers.<sup>1</sup></p>
<p><strong>Third</strong>, InnoCare must aggressively pursue “outpatient-ready” safety data. If registrational trials can definitively show that mesutoclax does not require the same five-week titration or intensive laboratory monitoring as the first-generation benchmark, the drug can capture the vast and underserved community oncology market in the US.<sup>1</sup></p>
<p><strong>Finally</strong>, the displacement-led strategy must be the core of the 2030–2035 commercial plan. The majority of mesutoclax revenue ($1.24 billion out of $1.85 billion) will come from switching patients away from the venetoclax benchmark.<sup>1</sup> Success, therefore, hinges not just on clinical superiority, but on a “frictionless” switching narrative that makes it easy for clinicians to transition their established patients to the next-generation standard.<sup>1</sup></p>
""",
    "21.1. Summary of Mesutoclax Opportunity": """
<h2>21.1. Summary of Mesutoclax Opportunity (2025–2035)</h2>
<p>The table below summarises mesutoclax’s opportunity across the forecast period.  Revenue is projected to grow from zero in 2025 to $1.85 billion by 2035, driven by both displacement of the incumbent venetoclax and expansion into new indications.</p>
<table>
  <thead>
    <tr><th>Metric</th><th>2025</th><th>2030</th><th>2035</th></tr>
  </thead>
  <tbody>
    <tr><td>Mesutoclax Global Revenue (USD M)</td><td>0.0</td><td>531.12</td><td>1,845.63</td></tr>
    <tr><td>Displacement Value (USD M)</td><td>0.0</td><td>355.22</td><td>1,244.74</td></tr>
    <tr><td>Expansion Value (USD M)</td><td>0.0</td><td>175.90</td><td>600.89</td></tr>
    <tr><td>Market Share (%)</td><td>0.0%</td><td>10.32%</td><td>22.16%</td></tr>
  </tbody>
</table>
""",
}

# ----------------------------------------------------------------------------
# Navigation and presentation mode
# ----------------------------------------------------------------------------
# Determine the current chapter selection.  Use a session state variable to
# persist the user’s choice across reruns.  This ensures the navigation radio
# button reflects the current page.
if "nav_choice" not in st.session_state:
    st.session_state.nav_choice = list(CHAPTERS.keys())[0]

st.session_state.nav_choice = st.sidebar.radio("Select Section", list(CHAPTERS.keys()), index=list(CHAPTERS.keys()).index(st.session_state.nav_choice))

# Presentation mode toggle: when activated, a burgundy header displays the
# current chapter and scenario (if applicable).  This provides a slide-like
# experience reminiscent of a consulting deck.  The toggle persists in
# session state so it remains consistent across navigations.
if "presentation" not in st.session_state:
    st.session_state.presentation = False
st.session_state.presentation = st.sidebar.toggle("Presentation Mode", value=st.session_state.presentation)

# Render header if presentation mode is on
if st.session_state.presentation:
    st.markdown(
        f"""
        <div style="background:{BURGUNDY};padding:30px;border-radius:15px;color:white;text-align:center;margin-bottom:20px;animation: fadeIn 0.6s;">
            <h1 style="margin-bottom:5px;">{st.session_state.nav_choice}</h1>
            <p style="margin-top:0;font-size:16px;">Global Selective BCL‑2 Inhibitors Market (2025–2035)</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------------------------------------------------------
# Render the selected chapter.  Charts are embedded at logical points in
# specific chapters.  The remainder of the report is displayed using the
# stored HTML.  At the end of each chapter, a standard footer reinforces
# confidentiality and provides contact details.
# ----------------------------------------------------------------------------
selected_chapter = st.session_state.nav_choice

# Display the chapter content
st.markdown(CHAPTERS[selected_chapter], unsafe_allow_html=True)

# Insert charts for particular chapters
if selected_chapter == "4. Market Size and Growth Insights":
    plot_indication_chart()
elif selected_chapter == "11. Regional Landscape and Adoption Outlook":
    plot_region_chart()
elif selected_chapter == "21.1. Summary of Mesutoclax Opportunity":
    plot_mesutoclax_chart()

# Standard footer
st.markdown(
    """
    ---
    <p style="font-size:12px;">Confidential &amp; Proprietary<br>© 2026 Strategic Market Research<br>
    To access the full report: info@strategicmarketresearch.com</p>
    """,
    unsafe_allow_html=True,
)