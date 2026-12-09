# Final project presentation script

**Presenter:** Zixiao Xie  
**Target length:** about 8 minutes, followed by questions

## 1. Point — about 1 minute

Hello, my name is Zixiao Xie. My project is called **China and the United States: Two Carbon Stories**.

The main point is simple: China has the larger national total in the latest year, but national totals and per-person emissions answer different questions. Looking at both measures, together with population and economic context, gives a more careful picture than ranking countries by one number.

*(Open the public app and leave the “📖 The story” tab selected. Point to the headline and the two metric cards.)*

## 2. Data — about 1 minute

The main data comes from Our World in Data's CO₂ and Greenhouse Gas Emissions grapher. I use territorial annual emissions and emissions per person for China and the United States. The two contextual datasets are population and GDP per person. They are useful because a national total depends partly on how many people live in a country, while economic development helps put changes in production and living standards in context.

The data is loaded from public URLs, filtered to the two countries, and cached by the app. The public app also provides source links and a downloadable table in the Data tab. These values are territorial estimates, so they do not describe the emissions embodied in imported goods or differences among households inside a country.

*(Click “ℹ️ About” briefly to show the source links, then click “📊 Data” and show the year selector and download button.)*

## 3. Story — about 3 minutes

I start with the national total because it shows overall scale. The bar chart makes the latest comparison easy to read: China's total is larger in the latest available year. This is an important result, but it is not the end of the story.

*(Return to “📖 The story” and point first to the bar chart.)*

The next chart changes the denominator to people. It keeps the countries and time period but measures tonnes of CO₂ per person. This helps explain why a large national total should not automatically be interpreted as a larger average individual footprint. The chart has country colors, a matching line-style encoding, labels, tooltips, and a written explanation above it, so the comparison does not depend on color alone.

*(Move over the per-person chart to show a tooltip. Point to the legend and the line styles.)*

The first contextual view is population. A country with more residents can have a larger total even when its per-person value is closer to the other country. I begin this view at 1800 so the public-facing axis does not display reconstructed BCE years as negative calendar values.

The second contextual view is GDP per person. It is not proof that GDP alone causes every emissions change. Instead, it gives readers economic context for changing production and living standards. Together, the contextual views explain why totals, averages, population, and economic output should be read as different dimensions of one story.

*(Scroll down slowly to show both contextual charts and the explanatory text.)*

## 4. One decision — about 2 minutes

The main design decision for the public audience was to separate the story from exploration. The Story tab presents the conclusion first and uses a small number of focused charts. The Explore tab lets a reader choose either annual total emissions or emissions per person and select a year range. The Data tab provides the actual filtered table and a CSV download. This follows the sequence: first understand the point, then investigate it, then inspect the data.

*(Click “🔎 Explore”. Select “Emissions per person,” change the year range, and hover over one point.)*

I also made accessibility improvements. The app includes written summaries before the main charts, larger chart labels, clear axis titles, a table, tooltips, keyboard-friendly Streamlit controls, and redundant country encoding with both color and line style. The About tab explains the caveats and links to the original sources.

*(Open “ℹ️ About” and point to the accessibility/caveats paragraph.)*

## 5. What's next — about 1 minute

If I continued this project, I would add sector-level emissions and possibly consumption-based emissions. That would help distinguish changes in electricity, industry, transport, and trade. I would also test the app with more users and screen-reader settings to improve accessibility further.

The main takeaway is that a responsible comparison needs both scale and context. China and the United States tell different stories depending on whether we ask about national totals or average emissions per person. Thank you.

*(End on the Story tab with the headline visible. Stop the recording after the final sentence.)*

