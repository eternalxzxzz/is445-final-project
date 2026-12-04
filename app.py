import io
from datetime import date

import altair as alt
import pandas as pd
import streamlit as st

TOTAL_URL = "https://ourworldindata.org/grapher/annual-co2-emissions-per-country.csv?v=1&csvType=full&useColumnShortNames=false"
PC_URL = "https://ourworldindata.org/grapher/co2.csv?v=1&csvType=full&useColumnShortNames=true"
COUNTRIES = ["China", "United States"]

st.set_page_config(page_title="Two Carbon Emitters", page_icon="🌍", layout="wide")

@st.cache_data(show_spinner="Loading the latest OWID data…")
def load_data():
    total = pd.read_csv(TOTAL_URL, storage_options={"User-Agent": "IS445-final-project/1.0"})
    total = total.rename(columns={"Annual CO₂ emissions": "annual_emissions"})
    total = total[["Entity", "Code", "Year", "annual_emissions"]]
    pc = pd.read_csv(PC_URL, storage_options={"User-Agent": "IS445-final-project/1.0"})
    pc = pc.rename(columns={"entity": "Entity", "code": "Code", "year": "Year", "emissions_total_per_capita": "per_capita"})
    pc = pc[["Entity", "Code", "Year", "per_capita"]]
    return total.merge(pc, on=["Entity", "Code", "Year"], how="left").query("Entity in @COUNTRIES").dropna()

df = load_data()
years = sorted(df.Year.unique())
latest = int(max(years))
st.title("China and the United States: two carbon stories")
st.caption("A public data story built from Our World in Data's territorial CO₂ emissions data.")

st.markdown("### The headline")
latest_df = df[df.Year == latest].set_index("Entity")
if set(COUNTRIES).issubset(latest_df.index):
    lead = latest_df.loc["China", "annual_emissions"] / latest_df.loc["United States", "annual_emissions"]
    st.info(f"In {latest}, China's territorial emissions were about **{lead:.1f}×** the United States total, while the per-person comparison tells a different story. Use the tabs below to explore why the denominator matters.")

tab_story, tab_explore, tab_data, tab_about = st.tabs(["The story", "Explore", "Data", "About"])

with tab_story:
    st.subheader("Totals and averages answer different questions")
    c1, c2 = st.columns(2)
    with c1:
        st.metric(f"China total, {latest}", f"{latest_df.loc['China', 'annual_emissions'] / 1e9:.2f} bn tonnes")
    with c2:
        st.metric(f"United States total, {latest}", f"{latest_df.loc['United States', 'annual_emissions'] / 1e9:.2f} bn tonnes")
    st.markdown("China's larger population and industrial scale make its national total larger in recent years. But a national total is not an average person's footprint. The per-capita chart below keeps the same countries and years while changing the measure.")
    story_pc = alt.Chart(df).mark_line(point=True).encode(
        x=alt.X("Year:Q", title="Year"), y=alt.Y("per_capita:Q", title="Tonnes CO₂ per person"),
        color=alt.Color("Entity:N", title="Country"), tooltip=["Entity", "Year", alt.Tooltip("per_capita:Q", format=".2f")]
    ).properties(title="Per-person emissions do not mirror national totals", height=360).interactive()
    st.altair_chart(story_pc, use_container_width=True)
    st.markdown("The chart supports a careful conclusion: totals describe the scale of national emissions, while per-capita values describe an average associated with each resident. Neither measure alone is a complete account of responsibility or climate impact.")

with tab_explore:
    st.subheader("Explore the two measures")
    measure = st.radio("Measure", ["annual_emissions", "per_capita"], format_func=lambda x: "Annual total emissions" if x == "annual_emissions" else "Emissions per person", horizontal=True)
    start, end = st.slider("Year range", min_value=int(min(years)), max_value=latest, value=(max(int(min(years)), 1900), latest))
    view = df.query("Year >= @start and Year <= @end")
    ytitle = "Tonnes CO₂" if measure == "annual_emissions" else "Tonnes CO₂ per person"
    chart = alt.Chart(view).mark_line(point=True).encode(
        x=alt.X("Year:Q", title="Year"), y=alt.Y(f"{measure}:Q", title=ytitle),
        color=alt.Color("Entity:N", title="Country"), tooltip=["Entity", "Year", alt.Tooltip(f"{measure}:Q", format=",.2f")]
    ).properties(title="Select a measure and time window", height=450).interactive()
    st.altair_chart(chart, use_container_width=True)
    st.caption("Interaction: zoom or pan with the mouse/trackpad; the controls above select the analytical measure and time window.")

with tab_data:
    st.subheader("Filtered data")
    chosen_year = st.select_slider("Show year", options=years, value=latest)
    st.dataframe(df[df.Year == chosen_year].sort_values("annual_emissions", ascending=False), use_container_width=True, hide_index=True)
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download filtered CSV", csv, "china_us_co2.csv", "text/csv")

with tab_about:
    st.subheader("About this project")
    st.markdown("**Group member:** Zixiao Xie.  \n**Dataset:** Our World in Data — CO₂ and Greenhouse Gas Emissions.  \n**License:** CC BY 4.0, with attribution.  \n**Retrieved:** " + str(date.today()) + ".")
    st.markdown("### Accessibility and caveats")
    st.markdown("Charts use text labels, legends, tooltips, and controls in addition to color. The written story states the main conclusion before the interactive chart. Keyboard-accessible Streamlit controls are provided for measure and year selection. Values are territorial estimates and may be revised by the source.")
    st.markdown("[Open the OWID source page](https://ourworldindata.org/grapher/co2) · [Read the project data notes](DATA_SOURCES.md)")
