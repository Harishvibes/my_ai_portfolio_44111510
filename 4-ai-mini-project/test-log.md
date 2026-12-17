# Movie Recommendation Assistant – Test Log

## Project information
- Project: AI-09 Movie Recommendation Assistant
- Technology: Python, Streamlit, Pandas, Groq API
- Model: openai/gpt-oss-20b
- Dataset: `data/movies.csv` (207 movie records, 7 columns)
- Test inputs for invalid files: `docs/test-inputs/`

## How to read this log
- **Pandas check** = the shortlist size I calculated with the same Pandas filtering logic as `app.py` for that input (assuming the genres shown). It does not depend on the AI.
- **Live result** = what I saw in the running app. **Status** = PASS / FAIL.
- ⚠ FILL = you must run the test in the live app and write what you saw. Do not copy the expected result unless it really happened.

## Test cases (13)
| No. | Test scenario | Input | Expected result | Pandas check | Live result | Status |
|---|---|---|---|---|---|---|
| 1 | Load default dataset | "Load project movies.csv" ticked | Dataset loads, preview table shown | 207 rows, 7 columns, 0 missing | Dataset loaded successfully | PASS |
| 2 | Upload a valid CSV | Upload `data/movies.csv` | Success message and preview | 207 rows | Movie data displayed | PASS |
| 3 | Upload CSV with wrong columns | `docs/test-inputs/invalid_missing_columns.csv` | Clear error "Missing required columns: …" and app stops | Missing: movie_id, title, language, genres, year, rating, plot | ⚠ FILL | ⚠ FILL |
| 4 | Upload empty CSV (header only) | `docs/test-inputs/empty_header_only.csv` | Clear error "The uploaded CSV file is empty." | 0 rows | ⚠ FILL | ⚠ FILL |
| 5 | Feel-good mood + favourites | Favourites: `Inception, Interstellar` · Mood: Feel-good | Light genres (comedy / family / adventure); Inception and Interstellar not recommended | e.g. genres comedy+family+adventure → 102 shortlisted | ⚠ FILL | ⚠ FILL |
| 6 | Thrilling mood | Favourite: `The Dark Knight` · Mood: Thrilling | Thriller / action / crime titles; no duplicates | e.g. thriller+action+crime+mystery → 93 shortlisted; top Pandas-ranked: Maharaja, Heat, Vikram Vedha | ⚠ FILL | ⚠ FILL |
| 7 | Favourites personalise the result | Favourites: `Titanic, 96` · Mood: Romantic | Romance / drama titles; "why you may like it" mentions Titanic or 96 | e.g. romance+drama → 147 shortlisted | ⚠ FILL | ⚠ FILL |
| 8 | Exclude watched = ON | Favourite: `Inception` · Mood: Feel-good · Watched: the first 3 titles you got in Test 5 | Watched titles do not appear | Shortlist drops by the number of watched titles (simulated: 84 → 81) | ⚠ FILL | ⚠ FILL |
| 9 | Exclude watched = OFF | Same as Test 8, untick the option | Watched titles may appear again | Shortlist is not reduced (84) | ⚠ FILL | ⚠ FILL |
| 10 | Favourite not in catalogue | Favourite: `Zzz Unknown Film` · Mood: Feel-good | Info message "favourite movies were not found…", recommendations by mood only, no crash | No favourite genres/languages → mood filter only (e.g. comedy+family → 77) | ⚠ FILL | ⚠ FILL |
| 11 | Unusual mood word | Mood: Custom → `melancholic` | No crash; genres come only from the catalogue list; sensible picks or a clear warning | – | ⚠ FILL | ⚠ FILL |
| 12 | Gibberish mood | Mood: Custom → `xyzqw` | No crash; either catalogue genres or the warning "Could not match that mood to a genre" | – | ⚠ FILL | ⚠ FILL |
| 13 | Fewer than 3 matches | Favourite: `Zzz Unknown Film` · Mood: Custom `scary and spooky` · Watched: `Train to Busan, Get Out` · Exclude watched ON | Shows only the available matches and the message "Fewer than 3 suitable movies…"; no invented titles | Horror catalogue titles = 4; after excluding 2 watched → **2** (Tumbbad, A Quiet Place) | ⚠ FILL | ⚠ FILL |

> Test 13 depends on the AI mapping "scary and spooky" to the catalogue genre `horror`. If it maps to other genres too, change the mood to `horror` and note this in "Live result".

## Recommendation validation (check on every test that shows cards)
- [ ] Every recommended title exists in `movies.csv` (the app only shows rows found by `movie_id`).
- [ ] No duplicate recommendations.
- [ ] Recommendations match the shortlisted genres.
- [ ] No invented titles.
- [ ] Details (year, rating, language, plot) are exactly as in the CSV.

## Failure observations
⚠ FILL: list every FAIL and why (for example: "Test 11 – AI returned a genre not in the list; the app removed it and showed the warning" or "Rate-limit message appeared; retried after one minute"). If everything passed, write "No failures in this round" and note any slow or odd behaviour you saw.

Known limitations (from code review):
- The dataset is AI-generated, so titles/ratings are not verified facts.
- The app has no separate "preferred language" box; language preference comes only from the languages of the favourites that are found in the catalogue.
- The mood drop-down has no "Horror" option; horror is reached through the Custom mood.

## Prompt improvement and re-testing

### Change (ONE prompt change)
In the mood prompt, **before:** "Use common movie genre names." → **after:** "Choose 1 to 4 genres ONLY from this list: {catalogue_genres}". Files: `prompts/01_mood_to_genre_prompt_VERSION1_before.txt` and `prompts/01_mood_to_genre_prompt.txt`.

### Why
In a simulated test, names such as "Science Fiction" and "Suspense" matched **0** catalogue genres and **0** movies (catalogue spelling: sci-fi, mystery, thriller). With the catalogue spellings the same genres match **3** genres and **71** movies (Pandas count).

### Re-test (live app) – same inputs before and after
| Input (same for both runs) | Before: genres returned | Before: movies shortlisted | After: genres returned | After: movies shortlisted | Better? |
|---|---|---|---|---|---|
| Custom mood `mind-bending` + favourite `Inception` | ⚠ FILL | ⚠ FILL | ⚠ FILL | ⚠ FILL | ⚠ FILL |
| Custom mood `melancholic` + favourite `Titanic` | ⚠ FILL | ⚠ FILL | ⚠ FILL | ⚠ FILL | ⚠ FILL |
| Custom mood `edge-of-the-seat` + favourite `Se7en` | ⚠ FILL | ⚠ FILL | ⚠ FILL | ⚠ FILL | ⚠ FILL |

**How to run the "before" version:** temporarily replace the last two lines of `mood_prompt` in `app.py` with the VERSION1 text, run the three inputs, then restore the current prompt and run them again.

### Honest conclusion
⚠ FILL: write one honest sentence, for example "The change helped in 2 of 3 inputs (more movies shortlisted); in the third input there was no difference." If it did not help, say so.

## Responsible AI and security checks
- **Catalogue-only:** the AI gets only the top 20 shortlisted rows; code verifies each returned `movie_id` is in that shortlist and shows details from the CSV, never from the AI.
- **No invented titles:** unknown IDs are dropped; if none are valid, an error message is shown.
- **Pandas does the maths:** filtering, counts and the shortlist size come from Pandas, not the LLM.
- **Minimum data to the AI:** the full CSV is never pasted into a prompt.
- **No spoilers:** the prompt rule says "Do not reveal spoilers beyond the supplied plot". ⚠ FILL: confirm on 5 outputs that explanations do not add plot twists.
- **Privacy:** no real personal or confidential data; the CSV is synthetic; user input is only movie titles and a mood.
- **Secrets:** API key is read from Streamlit secrets / `.env`; `.env` and `.streamlit/secrets.toml` are in `.gitignore`; only `.env.example` is committed.
- **Error handling:** rate limit, API error, invalid AI JSON and empty results each show a clear message.

### Genre-consistency check of 5 recommendations
Pandas-ranked top 5 for Test 6 (Thriller mood, favourite The Dark Knight) – checked with a script:

| Movie | Genres in CSV | Contains a mood genre (thriller/action/crime/mystery)? |
|---|---|---|
| Maharaja | Action\|Crime\|Drama\|Thriller | Yes |
| Heat | Action\|Crime\|Drama\|Thriller | Yes |
| Vikram Vedha | Action\|Crime\|Drama\|Thriller | Yes |
| Sicario | Action\|Crime\|Drama\|Thriller | Yes |
| Se7en | Crime\|Drama\|Mystery\|Thriller | Yes |

Live check: ⚠ FILL – write the 5 titles the app actually recommended in Test 6 and tick "Yes/No" for each in the same way.

## Final test summary
- Total test cases: 13
- Passed: ⚠ FILL
- Failed: ⚠ FILL
- Pending: 0 (every test must be run before submitting)
