# 🎬 AI-09 Movie Recommendation Assistant

**Live app:** https://myaiportfolio44111510-movie-recommendation-assistant.streamlit.app/
**Author:** Harish Kumar V · Generative AI Module, SIST Phase 3 Technical Training (T.I.M.E.)

## 1. Problem and dataset source
**Problem (one line):** Users find it slow to pick a movie from a large catalogue, and generic suggestions ignore their mood and favourite films.
**Solution:** an app where the user enters favourite movies and a mood; Pandas shortlists from the catalogue and an AI explains its picks – only from the catalogue.

**Dataset:** `data/movies.csv` – 207 movies, 7 columns (`movie_id, title, language, genres, year, rating, plot`), genres separated by `|`. Source: **synthetic – generated with an AI tool** using a dataset prompt (see `../1-prompt-templates/04-task-decomposition-dataset.md`), checked with Pandas (207 unique IDs, no missing values, no duplicate titles). Ratings and years are not guaranteed to be real. No personal data.

## 2. AI workflow and prompts
| Step | What happens | Done by |
|---|---|---|
| 1 | Upload CSV (`st.file_uploader`) or load the sample; preview with `st.dataframe`; validate required columns, empty file, duplicate IDs | Pandas |
| 2 | Mood → genres as JSON, only from the catalogue's genre list | Groq LLM (prompt 1) |
| 3 | Shortlist by mood-genre overlap + favourites' genre/language overlap; remove favourites and (optionally) watched titles; rank by overlap then rating; keep top 20 | Pandas |
| 4 | Rank, write a one-line reason and a "why you may like it" note linking to the favourites | Groq LLM (prompt 2) |
| 5 | Keep only `movie_id`s that exist in the shortlist, drop duplicates, show top 5 cards with details taken from the CSV | Pandas |

All prompts are in [`prompts/`](./prompts). If fewer than 3 movies match, the app shows what exists and says so.

## 3. Model used
`openai/gpt-oss-20b` through the **Groq API** only (`temperature` 0.2 for mood mapping, 0.3 for ranking).

## 4. Test results (pass / fail)
13 test cases are in [`test-log.md`](./test-log.md), including a favourite that is not in the catalogue, unusual mood words, and a fewer-than-3-matches case.
**Result:** ⚠ FILL – "X passed, Y failed out of 13" (copy from the Final Test Summary in `test-log.md`).
**Failures and reasons:** ⚠ FILL – one line per failure, or "none".

## 5. Improvement and re-test
**One change:** the mood prompt changed from "Use common movie genre names" to "Choose 1 to 4 genres ONLY from this list: {catalogue_genres}".
**Why:** "Science Fiction" and "Suspense" matched 0 catalogue genres (0 movies), while "sci-fi, mystery, thriller" match 71 movies.
**Re-test result:** ⚠ FILL – one honest sentence from the re-test table in `test-log.md` (did it help? how much?).

## 6. Responsible AI checks
- Recommendations come only from the shortlisted CSV rows; returned IDs are verified in code and details are read from the CSV.
- Counts, filters and the shortlist are computed with Pandas, never by the LLM.
- Only the needed columns of the top 20 rows are sent to the AI – never the full CSV.
- No plot spoilers beyond the one-line CSV plot (prompt rule + manual check).
- Genre consistency checked on 5 recommendations (see `test-log.md`).
- No real personal or confidential data; API key is stored in Streamlit secrets / `.env` (ignored by Git); only `.env.example` is committed.
- API errors, rate limits, empty results and invalid AI output show clear messages.

## 7. Run locally
```bash
pip install -r requirements.txt
cp .env.example .env          # put your own GROQ_API_KEY inside .env
streamlit run app.py
```
Deployment (Streamlit Community Cloud): main file `4-ai-mini-project/app.py`; add `GROQ_API_KEY = "your-key"` in **App settings → Secrets**.

## 8. Project structure
```
4-ai-mini-project/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── test-log.md
├── data/movies.csv
├── prompts/            (all prompts)
└── docs/               (project documentation PDF, test input files)
```
