import io
from datetime import date

import altair as alt
import pandas as pd
import streamlit as st

TOTAL_URL = "https://ourworldindata.org/grapher/annual-co2-emissions-per-country.csv?v=1&csvType=full&useColumnShortNames=false"
PC_URL = "https://ourworldindata.org/grapher/co2.csv?v=1&csvType=full&useColumnShortNames=true"
POPULATION_URL = "https://ourworldindata.org/grapher/population.csv?v=1&csvType=full&useColumnShortNames=true"
GDP_URL = "https://ourworldindata.org/grapher/gdp-per-capita-worldbank.csv?v=1&csvType=full&useColumnShortNames=true"
COUNTRIES = ["China", "United States"]
CONTEXT_START_YEAR = 1800

st.set_page_config(page_title="Two Carbon Emitters", page_icon="🌍", layout="wide")

st.markdown(
    """
    <style>
    .stMarkdown p { font-size: 1.12rem; line-height: 1.65; }
    .stCaption { font-size: 1rem; }
    [data-baseweb="tab"] { font-size: 1.08rem; }
    [data-testid="stMetricLabel"] { font-size: 1.05rem; }
    [data-testid="stMetricValue"] { font-size: 2.05rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


def readable_chart(chart):
    return (
        chart.configure_axis(labelFontSize=14, titleFontSize=16)
        .configure_legend(labelFontSize=14, titleFontSize=16)
        .configure_title(fontSize=18)
    )


@st.cache_data(show_spinner="Loading the latest OWID data…")
def load_data():
    total = pd.read_csv(TOTAL_URL, storage_options={"User-Agent": "IS445-final-project/1.0"})
    total = total.rename(columns={"Annual CO₂ emissions": "annual_emissions"})
    total = total[["Entity", "Code", "Year", "annual_emissions"]]
    pc = pd.read_csv(PC_URL, storage_options={"User-Agent": "IS445-final-project/1.0"})
    pc = pc.rename(columns={"entity": "Entity", "code": "Code", "year": "Year", "emissions_total_per_capita": "per_capita"})
    pc = pc[["Entity", "Code", "Year", "per_capita"]]
    return total.merge(pc, on=["Entity", "Code", "Year"], how="left").query("Entity in @COUNTRIES").dropna()

@st.cache_data(show_spinner="Loading contextual datasets…")
def load_context():
    headers = {"User-Agent": "IS445-final-project/1.0"}
    population = pd.read_csv(POPULATION_URL, storage_options=headers).rename(
        columns={"entity": "Entity", "code": "Code", "year": "Year", "population_historical": "population"}
    )[["Entity", "Code", "Year", "population"]]
    gdp = pd.read_csv(GDP_URL, storage_options=headers).rename(
        columns={"entity": "Entity", "code": "Code", "year": "Year", "ny_gdp_pcap_pp_kd": "gdp_per_capita"}
    )[["Entity", "Code", "Year", "gdp_per_capita"]]
    # The OWID population series includes reconstructed BCE years.  Keep the
    # contextual view aligned with the modern emissions comparison so the x-axis
    # is readable to a public audience and does not show negative years.
    population = population.query("Entity in @COUNTRIES and Year >= @CONTEXT_START_YEAR").dropna()
    gdp = gdp.query("Entity in @COUNTRIES").dropna()
    return population, gdp

df = load_data()
population_df, gdp_df = load_context()
years = sorted(df.Year.unique())
latest = int(max(years))
st.title("China and the United States: Two Carbon Stories")
st.caption("By Zixiao Xie · A public data story built from Our World in Data's territorial CO₂ emissions data.")

st.markdown("### The headline")
latest_df = df[df.Year == latest].set_index("Entity")
if set(COUNTRIES).issubset(latest_df.index):
    lead = latest_df.loc["China", "annual_emissions"] / latest_df.loc["United States", "annual_emissions"]
    st.info(f"In {latest}, China's territorial emissions were about **{lead:.1f}×** the United States total, while the per-person comparison tells a different story. Use the tabs below to explore why the denominator matters.")

st.markdown("### Why this comparison matters")
st.markdown(
    "Carbon emissions are not only an environmental measure; they also raise questions about responsibility and fairness. "
    "National totals describe a country's overall contribution to global emissions, while per-person values show a different "
    "perspective on average individual responsibility. Comparing both measures helps us avoid drawing conclusions from a single number."
)
st.markdown(
    "Population and economic development provide additional context for the comparison. They do not prove direct causation, "
    "but they help explain why emissions patterns differ between China and the United States. Start with **The story**, use "
    "**Explore** to change the measure and time window, and use **Data** to inspect or download the filtered values."
)

tab_story, tab_explore, tab_data, tab_about = st.tabs(["📖 The story", "🔎 Explore", "📊 Data", "ℹ️ About"])

with tab_story:
    st.subheader("Totals and averages answer different questions")
    c1, c2 = st.columns(2)
    with c1:
        st.metric(f"China total, {latest}", f"{latest_df.loc['China', 'annual_emissions'] / 1e9:.2f} bn tonnes")
    with c2:
        st.metric(f"United States total, {latest}", f"{latest_df.loc['United States', 'annual_emissions'] / 1e9:.2f} bn tonnes")
    st.markdown("China's larger population and industrial scale make its national total larger in recent years. But a national total is not an average person's footprint. The per-capita chart below keeps the same countries and years while changing the measure.")
    latest_totals = latest_df.reset_index()[["Entity", "annual_emissions"]]
    total_chart = readable_chart(
        alt.Chart(latest_totals)
        .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
        .encode(
            x=alt.X("Entity:N", title=None, sort=COUNTRIES, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("annual_emissions:Q", title="Annual emissions (tonnes CO₂)"),
            color=alt.Color("Entity:N", title="Country"),
            strokeDash=alt.StrokeDash("Entity:N", title="Country"),
            tooltip=["Entity", alt.Tooltip("annual_emissions:Q", title="Tonnes CO₂", format=",.0f")],
        )
        .properties(
            title=f"National total emissions in {latest}",
            description="A bar comparison of China's and the United States' territorial CO2 emissions in the latest available year.",
            height=280,
        )
    )
    st.altair_chart(total_chart, use_container_width=True)
    st.caption("This bar chart emphasizes national scale. The line chart below changes the denominator to people.")
    story_pc = readable_chart(alt.Chart(df).mark_line(point=True).encode(
        x=alt.X("Year:Q", title="Year"), y=alt.Y("per_capita:Q", title="Tonnes CO₂ per person"),
        color=alt.Color("Entity:N", title="Country"),
        strokeDash=alt.StrokeDash("Entity:N", title="Country"),
        tooltip=["Entity", "Year", alt.Tooltip("per_capita:Q", format=".2f")]
    ).properties(title="Per-person emissions do not mirror national totals", description="A time series comparing territorial carbon dioxide emissions per person in China and the United States.", height=360).interactive())
    st.altair_chart(story_pc, use_container_width=True)
    st.markdown("The chart supports a careful conclusion: totals describe the scale of national emissions, while per-capita values describe an average associated with each resident. Neither measure alone is a complete account of responsibility or climate impact.")
    st.markdown("Population is an important piece of context: a country with more residents can have a larger national total even when its average per-person value is closer to another country's. Economic development is another piece of context. GDP per person helps readers see that emissions patterns reflect changing production and living standards, not just geography.")
    st.subheader("Two contextual views")
    st.caption("These views add context; they are not claims that population or GDP alone causes emissions.")
    pop_chart = readable_chart(alt.Chart(population_df).mark_line(point=True).encode(
        x=alt.X("Year:Q", title="Year"), y=alt.Y("population:Q", title="Population"),
        color=alt.Color("Entity:N", title="Country"),
        strokeDash=alt.StrokeDash("Entity:N", title="Country"),
        tooltip=["Entity", "Year", alt.Tooltip("population:Q", format=",.0f")]
    ).properties(title="Context 1: population changes the meaning of a national total", description="Historical population context for China and the United States from 1800 onward.", height=300).interactive())
    st.altair_chart(pop_chart, use_container_width=True)
    gdp_chart = readable_chart(alt.Chart(gdp_df).mark_line(point=True).encode(
        x=alt.X("Year:Q", title="Year"), y=alt.Y("gdp_per_capita:Q", title="GDP per person (2015 international-$)"),
        color=alt.Color("Entity:N", title="Country"),
        strokeDash=alt.StrokeDash("Entity:N", title="Country"),
        tooltip=["Entity", "Year", alt.Tooltip("gdp_per_capita:Q", format=",.0f")]
    ).properties(title="Context 2: economic development provides additional context", description="GDP per person context for China and the United States from 1990 onward.", height=300).interactive())
    st.altair_chart(gdp_chart, use_container_width=True)
    st.markdown("These contextual charts do not prove that population or GDP causes every emissions change. They help frame the comparison: national totals, per-person averages, population size, and economic output measure different dimensions of the same historical story. The dataset also measures territorial emissions, so imported goods and within-country inequality are not captured.")

with tab_explore:
    st.subheader("Explore the two measures")
    measure = st.radio("Measure", ["annual_emissions", "per_capita"], format_func=lambda x: "Annual total emissions" if x == "annual_emissions" else "Emissions per person", horizontal=True)
    start, end = st.slider("Year range", min_value=int(min(years)), max_value=latest, value=(max(int(min(years)), 1900), latest))
    view = df.query("Year >= @start and Year <= @end")
    ytitle = "Tonnes CO₂" if measure == "annual_emissions" else "Tonnes CO₂ per person"
    chart = readable_chart(alt.Chart(view).mark_line(point=True).encode(
        x=alt.X("Year:Q", title="Year"), y=alt.Y(f"{measure}:Q", title=ytitle),
        color=alt.Color("Entity:N", title="Country"),
        strokeDash=alt.StrokeDash("Entity:N", title="Country"),
        tooltip=["Entity", "Year", alt.Tooltip(f"{measure}:Q", format=",.2f")]
    ).properties(title="Select a measure and time window", description="An interactive time series driven by the measure and year-range controls.", height=450).interactive())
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
    st.markdown("[Open the main OWID source page](https://ourworldindata.org/grapher/co2)  \n[Open the population source](https://ourworldindata.org/grapher/population)  \n[Open the GDP source](https://ourworldindata.org/grapher/gdp-per-capita-worldbank)  \n[Read the project data notes](DATA_SOURCES.md)")
    st.markdown("[View the Part 1 analysis notebook on GitHub](https://github.com/eternalxzxzz/is445-final-project/blob/main/part1_data_exploration.ipynb)  \n[View the Part 2 dashboard notebook on GitHub](https://github.com/eternalxzxzz/is445-final-project/blob/main/part2_linked_dashboard.ipynb)")
