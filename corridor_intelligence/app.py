"""Alpine Energy & Freight Intelligence — scenario dashboard.
Proposal based on data provided by Jacob Wayne Kinnaird.
All supplied corridor statistics are provisional and require independent verification.
"""
import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Alpine Energy & Freight Intelligence", page_icon="🌐", layout="wide")

CORRIDORS = [
    {"Corridor": "Po Valley Backbone", "Route": "Turin – Milan – Brescia – Verona – Venice", "Links": "A4 / E64", "km": 402, "miles": 250, "Bottleneck": "Milan metro congestion", "Function": "Domestic manufacturing, power and gas grid exposure", "Status": "Verification pending"},
    {"Corridor": "Western Alpine", "Route": "Turin – Fréjus – Chambéry – Lyon", "Links": "A32 / A43 / E70", "km": 315, "miles": 195, "Bottleneck": "Fréjus Tunnel", "Function": "Italy–France freight; Savoie–Piémont HVDC co-location claim", "Status": "Verification pending"},
    {"Corridor": "Central Alpine", "Route": "Milan – Chiasso – Gotthard – Basel – Frankfurt", "Links": "A9 / A2 / A5 / E35", "km": 670, "miles": 415, "Bottleneck": "Gotthard Tunnel and transit constraints", "Function": "Lombardy–Rhine-Main industrial supply chain", "Status": "Verification pending"},
    {"Corridor": "Eastern Alpine", "Route": "Verona – Brenner – Innsbruck – Munich", "Links": "A22 / A13 / A12 / A8 / E45", "km": 444, "miles": 275, "Bottleneck": "Brenner Pass; tolls and truck restrictions", "Function": "Italy–Austria–Bavaria freight", "Status": "Verification pending"},
]
df = pd.DataFrame(CORRIDORS)
PAGES = ["Overview", "Corridors", "Energy & Grid", "Freight & Policy", "News", "AI Analyst", "Sources & Methodology"]

st.sidebar.title("ALPINE INTELLIGENCE")
st.sidebar.caption("Energy • Freight • EU policy")
page = st.sidebar.radio("Workspace", PAGES)
st.sidebar.divider()
st.sidebar.caption("Data status")
st.sidebar.warning("Source-provided estimates — verification pending")
st.sidebar.caption("No live telemetry or news feed is connected.")
st.title("Alpine Energy & Freight Intelligence")
st.caption("Business intelligence workspace | Proposal based on data provided by Jacob Wayne Kinnaird")
st.info("Evidence boundary: route distances and policy/engineering assertions below are source-provided estimates, not independently verified facts. No live data source is connected.")

if page == "Overview":
    st.subheader("Executive overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Core network estimate", f"{df['km'].sum():,} km", "4 corridors • provisional")
    c2.metric("Road distance estimate", f"{df['miles'].sum():,} mi")
    c3.metric("Cross-border corridors", "3 of 4")
    c4.metric("Connected live feeds", "0", "Integration not configured")
    left, right = st.columns([1.3, 1])
    with left:
        st.markdown("#### Estimated corridor lengths")
        st.bar_chart(df.set_index("Corridor")[["km"]], horizontal=True)
    with right:
        st.markdown("#### Monitoring priorities")
        st.markdown("- **Po Valley:** Milan congestion; industrial power-price exposure")
        st.markdown("- **Western Alps:** Fréjus capacity; verify HVDC co-location claim")
        st.markdown("- **Central Alps:** Gotthard constraints; Swiss transit regime")
        st.markdown("- **Eastern Alps:** Brenner restrictions, tolls and modal shift")
    st.markdown("#### Corridor snapshot")
    st.dataframe(df[["Corridor", "Links", "km", "Bottleneck", "Status"]], use_container_width=True, hide_index=True)
    st.caption("Combined total is the sum of the four supplied kilometre estimates (1,831 km). Distance estimates may use different route endpoints.")

elif page == "Corridors":
    st.subheader("Corridor register")
    q = st.text_input("Search routes, links, bottlenecks")
    view = df[df.apply(lambda row: q.lower() in " ".join(map(str, row.values)).lower(), axis=1)] if q else df
    st.dataframe(view, use_container_width=True, hide_index=True)
    st.download_button("Export corridor register (CSV)", view.to_csv(index=False).encode("utf-8"), "alpine_corridors.csv", "text/csv")
    st.markdown("#### Schematic network")
    st.code("FRANCE / LYON  ←  Chambéry — Fréjus — Turin — Po Valley A4 — Venice  → ADRIATIC\nSWITZERLAND / BASEL / FRANKFURT  ←  Milan — Chiasso — Gotthard\nAUSTRIA / MUNICH  ←  Verona — Brenner — Innsbruck", language="text")
    st.caption("Text schematic only; not a surveyed or geographically precise map.")

elif page == "Energy & Grid":
    st.subheader("Energy and grid exposure")
    st.markdown("This page organizes policy questions for investigation; it does not represent live grid telemetry.")
    st.markdown("#### Priority workstreams")
    st.markdown("- Industrial electricity and gas price exposure across the Po Valley manufacturing belt.")
    st.markdown("- Verify the Savoie–Piémont HVDC route, length, endpoints, commissioning status and actual right-of-way relationship to road infrastructure.")
    st.markdown("- Compare permitting, land-use and construction constraints for co-located transport and energy infrastructure.")
    st.markdown("- Record each source, publication date, geography, evidence grade and last review.")
    st.warning("The claimed 190 km Savoie–Piémont underground HVDC alignment and motorway co-location are unverified in this demo.")

elif page == "Freight & Policy":
    st.subheader("Freight and policy monitor")
    st.markdown("#### Cross-border policy questions")
    st.markdown("- France–Italy: validate freight-share estimates and Fréjus tunnel operating constraints.")
    st.markdown("- Switzerland: document current road-freight rules, transit limits, vignette requirements and modal-shift policy.")
    st.markdown("- Austria: track Brenner truck restrictions, toll surcharges and relevant EU/national proceedings.")
    st.markdown("- EU single market: compare cross-border harmonization objectives with national safety, environmental and topographic constraints.")
    st.markdown("#### Scenario-only economic sensitivity")
    a, b, c = st.columns(3)
    with a:
        annual_freight_value = st.number_input("Annual freight value exposed (€)", min_value=0, value=100000000, step=10000000)
    with b:
        disruption_pct = st.slider("Illustrative disruption (%)", 0, 50, 5)
    with c:
        pass_through_pct = st.slider("Illustrative cost pass-through (%)", 0, 100, 30)
    gross = annual_freight_value * disruption_pct / 100
    passed = gross * pass_through_pct / 100
    st.metric("Modeled gross exposure", f"€{gross:,.0f}")
    st.metric("Modeled pass-through amount", f"€{passed:,.0f}")
    st.caption("Scenario only. Inputs are user-editable assumptions, not observed losses, measured freight values, forecasts, or financial advice.")

elif page == "News":
    st.subheader("News & policy intelligence")
    st.write("A dedicated news workspace is ready for source integration. No live news provider or RSS feed is configured.")
    topic = st.selectbox("Topic filter", ["All topics", "Energy", "Freight", "EU policy", "Infrastructure"])
    status = st.selectbox("Evidence filter", ["All", "Verified reporting", "Editorial analysis", "Placeholder"])
    st.button("Refresh news", help="A real refresh requires a configured, authorized news API or RSS feed.")
    st.warning("Refresh unavailable: news integration is not configured. No current headlines are fabricated or implied.")
    placeholders = pd.DataFrame([
        {"Date": "—", "Topic": "Energy", "Headline": "Connect an authoritative energy-policy source", "Type": "Placeholder", "Source": "Not configured", "Status": "Placeholder"},
        {"Date": "—", "Topic": "Freight", "Headline": "Connect official corridor and freight updates", "Type": "Placeholder", "Source": "Not configured", "Status": "Placeholder"},
        {"Date": "—", "Topic": "EU policy", "Headline": "Connect European Commission and national policy feeds", "Type": "Placeholder", "Source": "Not configured", "Status": "Placeholder"},
        {"Date": "—", "Topic": "Infrastructure", "Headline": "Connect tunnel, grid and transport operator notices", "Type": "Placeholder", "Source": "Not configured", "Status": "Placeholder"},
    ])
    if topic != "All topics":
        placeholders = placeholders[placeholders["Topic"] == topic]
    if status != "All":
        placeholders = placeholders[placeholders["Status"] == status]
    st.dataframe(placeholders, use_container_width=True, hide_index=True)
    st.markdown("#### Recommended source registry")
    st.markdown("- European Commission / DG MOVE and DG ENER")
    st.markdown("- Official national transport and energy authorities")
    st.markdown("- Tunnel and motorway operators; transmission system operators")
    st.markdown("- Reputable news publishers, with article URLs and publication dates stored")
    st.caption("Once configured, each item should retain title, publisher, URL, published date, retrieval date, topic, evidence status and a short non-speculative summary.")


elif page == "AI Analyst":
    st.subheader("OpenAI-powered corridor analyst")
    st.write("Ask for a commercial comparison, risk summary, buyer briefing, or scenario analysis based on the corridor information in this dashboard.")
    st.warning("AI-generated analysis is advisory. Supplied corridor data remains verification pending; the model may be wrong. Do not enter secrets or confidential customer data.")
    import os
    try:
        api_key = st.secrets.get("OPENAI_API_KEY", "")
    except Exception:
        api_key = ""
    api_key = api_key or os.getenv("OPENAI_API_KEY", "")
    model = os.getenv("OPENAI_MODEL", "gpt-6.2-astra")
    question = st.text_area("Analysis request", placeholder="Compare commercial opportunities for the four corridors and list what needs independent verification.", height=140)
    if st.button("Generate analysis", type="primary", disabled=not bool(question.strip())):
        if not api_key:
            st.error("OpenAI API key is not configured. Set OPENAI_API_KEY in the server environment or Streamlit secrets.")
        else:
            try:
                from openai import OpenAI
                client = OpenAI(api_key=api_key)
                corridor_context = df.to_json(orient="records")
                response = client.responses.create(
                    model=model,
                    instructions=(
                        "You are a cautious transport, energy, and industrial-market analyst. "
                        "Use only the supplied corridor dataset and the user's request. "
                        "Treat every route statistic as source-provided and verification pending. "
                        "Do not invent live news, customer demand, market size, revenue, sources, or verified facts. "
                        "Separate observed inputs, assumptions, inferences, and recommendations. "
                        "Label calculations as scenarios and state what evidence would validate them. "
                        "Human decision-making remains primary; do not claim to execute external actions."
                    ),
                    input="CORRIDOR DATA (provisional):\n" + corridor_context + "\n\nUSER REQUEST:\n" + question.strip(),
                )
                st.markdown(response.output_text or "The API returned no text output.")
                st.caption(f"Model: {model} · Generated analysis; independently verify material claims.")
            except Exception as exc:
                st.error(f"OpenAI request failed: {type(exc).__name__}: {exc}")
    st.markdown("#### Configuration")
    st.code("OPENAI_API_KEY=your_server_side_api_key\nOPENAI_MODEL=gpt-6.2-astra", language="bash")
    st.caption("The API key is read only on the Streamlit server and is never displayed. Configure it through your deployment's secret manager; never commit the real key.")

else:
    st.subheader("Sources & methodology")
    st.markdown("**Attribution:** Proposal based on data provided by Jacob Wayne Kinnaird.")
    st.markdown("**Verification status:** Pending. This repository addition does not independently verify the distances, route designations, freight-share estimate, tunnel dimensions, or HVDC co-location claim.")
    st.markdown("**Arithmetic check:** 402 + 315 + 670 + 444 = 1,831 km. The four supplied mile estimates sum to 1,135 miles. These are sums of provided figures, not independent route measurements.")
    st.markdown("**Evidence grades:**")
    st.markdown("- Source-provided estimate — supplied in the originating brief.")
    st.markdown("- Independently verified — only after authoritative source, date and scope are recorded.")
    st.markdown("- Scenario only — calculations based on editable assumptions; not observed outcomes.")
    st.markdown("- Placeholder — no source content or live feed is connected.")
    st.markdown("**Known validation items:** mileage/endpoints; motorway and E-route labels; 80% freight-share claim; Fréjus/Gotthard dimensions; Brenner elevation; HVDC length, endpoints, route and co-location; current transit/toll rules.")
    st.markdown("**Last app render:** " + date.today().isoformat())
    st.caption("No external actions are performed by this dashboard. Economic impact outputs are illustrative only.")
