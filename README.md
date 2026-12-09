---
title: China vs. the United States — Two Carbon Stories
emoji: 🌍
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.68.0
app_file: app.py
pinned: false
---

# China vs. the United States: A Tale of Two Carbon Emitters

Final Project for IS 445. The project uses the Our World in Data CO₂ and Greenhouse Gas Emissions dataset to compare China and the United States across total annual emissions and emissions per person.

## Contents

- `part1_data_exploration.ipynb` — individual data exploration notebook.
- `part2_linked_dashboard.ipynb` — interactive Dashboard Notebook with linked Driver and Driven plots.
- `app.py` — Streamlit public visualization.
- `requirements.txt` — Python dependencies.
- `DATA_SOURCES.md` — data, license, limitations, and reproducibility notes.

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

This is an individual project by **Zixiao Xie**. Both notebooks load the data directly from the public OWID URLs, so they can be rerun without a local data file.

The public story includes two contextual visualizations: population and GDP per capita. Their sources and limitations are documented in `DATA_SOURCES.md`.

The public app is organized as a Martini-style story: the Story tab gives the main point, Explore supports comparison, Data provides the table and CSV download, and About documents sources, limitations, and accessibility choices. The Story tab includes a bar comparison as well as line charts so the visual forms match the questions being asked.

For the presentation, see `PRESENTATION_SCRIPT.md`. The Canvas upload checklist and links are in `SUBMISSION_CHECKLIST.md` and `SUBMISSION_LINKS.txt`.

## Project question

How do China and the United States differ when we look at annual territorial emissions, emissions per person, and the historical context behind those measures?

## Reproducibility note

OWID updates the underlying Global Carbon Budget data. The notebooks print the retrieval date and the latest year available so the results are transparent when the data changes.
