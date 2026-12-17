# Productivity Sample 3 – AI-Made Slide Outline

**Prompt used:** "Create a 7-slide outline to present my Movie Recommendation Assistant mini-project to my trainer. Give a title and 3 bullet points per slide. Use only the facts I give."

| Slide | Title | Bullets |
|---|---|---|
| 1 | Movie Recommendation Assistant (AI-09) | Name, course, batch · Tech: Streamlit, Pandas, Groq API · Model: openai/gpt-oss-20b |
| 2 | Problem | Choosing a movie from a large catalogue is slow · Generic suggestions ignore mood and favourites · Need personalised picks from a fixed catalogue |
| 3 | Dataset | `movies.csv` – 207 movies, 7 columns · Tamil, Hindi, English, Telugu, Malayalam and more · AI-generated (synthetic), pipe-separated genres |
| 4 | How it works | 1. Upload / load CSV and validate · 2. AI maps mood → genre JSON · 3. Pandas shortlists; AI ranks and explains · 4. Code verifies IDs, shows top 5 cards |
| 5 | Demo | Input: favourites + mood + watched list · Output: up to 5 cards (title, year, rating, reason) · Case with fewer than 3 matches |
| 6 | Testing and improvement | 10 test cases recorded in `test-log.md` · One prompt change: genre list from the catalogue · Before/after result (honest) |
| 7 | Responsible AI and next steps | Catalogue-only answers, no spoilers, no secrets in code · Limits: synthetic data, small regional-language coverage · Next: bigger dataset, posters, login |

## What I verified
- 207 rows, 7 columns, model name and live link checked against my repository.
- Test numbers on slide 6 copied from my final `test-log.md` (not estimated).
- Removed any AI claim I could not support (for example "accuracy percentages").
