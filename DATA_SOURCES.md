# Data sources and licensing

## Main dataset

Our World in Data, **CO₂ and Greenhouse Gas Emissions**:

- Chart page: https://ourworldindata.org/grapher/co2
- Annual total emissions CSV: https://ourworldindata.org/grapher/annual-co2-emissions-per-country.csv?v=1&csvType=full&useColumnShortNames=false
- Per-capita emissions CSV: https://ourworldindata.org/grapher/co2.csv?v=1&csvType=full&useColumnShortNames=true
- Population CSV: https://ourworldindata.org/grapher/population.csv?v=1&csvType=full&useColumnShortNames=true
- GDP per capita CSV: https://ourworldindata.org/grapher/gdp-per-capita-worldbank.csv?v=1&csvType=full&useColumnShortNames=true

The underlying annual fossil CO₂ series is sourced from the Global Carbon Project. The data represent territorial fossil CO₂ emissions and do not include emissions embodied in imported goods. International aviation and shipping are not assigned to individual countries in the national series.

## Contextual datasets

The population series adds demographic context: national emissions can be larger partly because a country has more residents. The GDP-per-capita series adds economic context: it helps readers compare emissions with changing economic output and living standards. Both contextual series are downloaded from OWID at runtime and are used as the two contextual visualizations in the Streamlit story. They are not causal controls; they are descriptive context for interpreting the primary CO₂ measures.

OWID's chart and data pages state that the dataset is available under the Creative Commons Attribution 4.0 International license (CC BY 4.0). This permits sharing and adaptation with appropriate attribution. The underlying source should also be credited in a final publication.

## Size and hosting plan

The full OWID CSV is fetched at runtime rather than committed to GitHub. This keeps the repository lightweight and avoids GitHub's large-file limitations. The app filters the two countries after loading the public source. The notebooks print the observed response size and number of rows when executed.

## Limitations

These are estimates, not direct sensor readings. Territorial emissions measure production within borders; they do not answer the same question as consumption-based emissions. Per-capita values are averages and do not describe inequality within either country. The latest year may be revised in future releases.
