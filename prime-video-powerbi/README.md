# Prime Video Content Analytics — Power BI Portfolio Project

**Project type:** Independent BI portfolio case study  
**Tools:** Power BI Desktop, Power Query, DAX, Excel/CSV, SQL (optional)  
**Data status:** The included 30-row catalogue is synthetic demonstration data. It is not an Amazon/Prime Video internal dataset and does not represent actual catalogue counts, viewing behaviour, subscriptions or revenue.

## Business questions
1. How is the catalogue distributed across Movies and TV Shows?
2. Which genres and release years have the largest content counts?
3. Which countries contribute the most titles?
4. How do ratings vary by genre and content type?
5. Where are catalogue gaps that a content acquisition team could investigate?

## Dashboard pages
- **Executive Overview:** total titles, movie/TV split, average rating, latest release year, titles by year.
- **Genre & Ratings:** genre mix, average rating by genre, content type comparison.
- **Geography:** titles by country, genre-country matrix.
- **Catalogue Quality:** missing ratings, missing metadata and duration distribution.

## Build in Power BI Desktop
1. Get Data → Text/CSV → `data/prime_video_catalogue_demo.csv`.
2. In Power Query, confirm data types: release_year whole number, rating decimal, remaining fields text.
3. Create the DAX measures in `powerbi/measures.dax`.
4. Use `docs/dashboard_blueprint.md` for visuals, filters and page layout.
5. Publish to Power BI Service only if you choose to share the report publicly. A public dashboard link is not included until you publish it.

## KPI definitions
- Catalogue Titles = row count of the content table.
- Movies = count of rows where content_type = Movie.
- TV Shows = count of rows where content_type = TV Show.
- Average Rating = average of rating, ignoring blanks.
- Recent Titles = count of titles released in the selected recent-year window (defined in DAX).

## Portfolio insight exercise
Use the visuals to identify a genre-country combination with low catalogue representation and formulate a content-acquisition question. Because this dataset is synthetic, any conclusion must be described as a demonstration of the analysis method, not a real Prime Video business finding.

## Suggested interview narrative
"I designed a content-catalogue BI dashboard around the questions a streaming content strategy team might ask: catalogue composition, genre coverage, release-year freshness, geography and ratings. I modelled the report using Power Query and DAX and documented how the report could support content-gap investigation. The included dataset is synthetic, so I don't claim access to Prime Video internal data."
