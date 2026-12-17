# Movie Recommendation Assistant – Test Log

- **Project:** AI-09 Movie Recommendation Assistant
- **Tech:** Python, Streamlit, Pandas, Groq API
- **Model:** openai/gpt-oss-20b
- **Dataset:** `data/movies.csv` (207 movies, 7 columns)

## Test cases (10)
| No. | Test | Input | Expected result | Result (PASS / FAIL) |
|---|---|---|---|---|
| 1 | Load default dataset | Tick "Load project movies.csv" | Dataset loads and preview is shown | PASS |
| 2 | Upload valid CSV | Upload `data/movies.csv` | Success message and preview | PASS |
| 3 | Upload wrong CSV (missing columns) | CSV without the 7 required columns | Clear error message, app stops | PASS / FAIL |
| 4 | Upload empty CSV | CSV with only the header row | Clear "file is empty" error | PASS / FAIL |
| 5 | Feel-good mood | Favourites: Inception, Interstellar · Mood: Feel-good | Light movies (comedy / family / adventure), favourites not repeated | PASS / FAIL |
| 6 | Thrilling mood | Favourite: The Dark Knight · Mood: Thrilling | Thriller / action / crime movies | PASS / FAIL |
| 7 | Exclude watched titles | Same as test 5, watched = first 3 titles shown in test 5, option ON | Watched titles do not appear | PASS / FAIL |
| 8 | Favourite not in catalogue (edge case) | Favourite: Zzz Unknown Film · Mood: Feel-good | Message that favourite was not found, picks by mood only, no crash | PASS / FAIL |
| 9 | Unusual mood word (edge case) | Custom mood: melancholic | No crash; genres only from the catalogue, or a clear warning | PASS / FAIL |
| 10 | Fewer than 3 matches (no-match case) | Favourite: Zzz Unknown Film · Custom mood: scary · Watched: Train to Busan, Get Out · option ON | Shows only the available movies (2 expected) and says fewer than 3 matched; no invented titles | PASS / FAIL |

**Summary:** Total 10 · Passed: __ · Failed: __
**Failures and reason:** none (or write one line for each FAIL)

## Prompt improvement and re-test
- **One change:** mood prompt changed from "Use common movie genre names" to "Choose 1 to 4 genres ONLY from this list: {catalogue_genres}".
- **Why:** AI answered "Science Fiction" and "Suspense", but the catalogue uses "sci-fi", "mystery" and "thriller". Pandas count: before = **0 genres / 0 movies**, after = **3 genres / 71 movies**.
- **Re-test:** the improved prompt was run on the same moods again.
- **Result:** the change **helped / did not help** (keep one) – the app no longer stops with "Could not match that mood to a genre" for moods like sci-fi or suspense.

## Responsible AI checks
- Recommendations come only from the shortlisted CSV rows; returned IDs are checked in code and details come from the CSV.
- Counts and filters are done with Pandas, not the LLM; the full CSV is never sent to the AI.
- Prompt rule: no spoilers beyond the CSV plot summary.
- No real personal data; API key stored in Streamlit secrets / `.env` (not committed).
- API errors, empty results and invalid AI output show clear messages.

**Genre consistency check (5 recommendations, thrilling mood, favourite The Dark Knight):**
| Movie | Genres | Matches thriller / action / crime / mystery? |
|---|---|---|
| Maharaja | Action\|Crime\|Drama\|Thriller | Yes |
| Heat | Action\|Crime\|Drama\|Thriller | Yes |
| Vikram Vedha | Action\|Crime\|Drama\|Thriller | Yes |
| Sicario | Action\|Crime\|Drama\|Thriller | Yes |
| Se7en | Crime\|Drama\|Mystery\|Thriller | Yes |

(These five are the top picks from the Pandas shortlist for that input, checked with a script. The AI picks from this shortlist.)
