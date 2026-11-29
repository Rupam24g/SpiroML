# Power BI Dashboard Blueprint

## Canvas and theme
- 16:9 report canvas.
- Dark navy background with Prime Video-inspired blue accents; use original styling and do not copy proprietary brand assets.
- Left-side slicers: Content Type, Genre, Country, Release Year, Age Certification.

## Page 1 — Executive Overview
Top KPI cards: Total Titles, Movie Share %, TV Show Share %, Average Catalogue Rating, Countries Represented.
Visuals: stacked column titles by release year and content type; horizontal bar titles by genre; donut content type mix.

## Page 2 — Genre & Ratings
Visuals: average rating by genre; title count by genre; matrix of genre × content type; slicers for country and year.
Decision prompt: Which genres have both meaningful catalogue presence and strong average ratings? Treat this as a descriptive signal, not causal performance.

## Page 3 — Geography
Visuals: title count by country; country × genre matrix; top countries table.
Decision prompt: Which country/genre combinations appear underrepresented in this sample?

## Page 4 — Catalogue Quality
Visuals: missing rating count; release-year distribution; duration distribution; table of records with incomplete metadata.
Decision prompt: Which records need metadata enrichment?

## Data model
Single dimension-like catalogue table is sufficient for this compact demo. For a larger dataset, split Genre, Country, Content Type and Calendar into dimensions and use a star schema.
