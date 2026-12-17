# 2 – AI Coding

## 1. Code written by AI
**Prompt used:** the "Task Decomposition 3" prompt (see `../1-prompt-templates/Mini-project-version1-prompt`).
**Tool output:** a Streamlit + Pandas + Groq app, now saved as `../4-ai-mini-project/app.py` (about 500 lines). It does five things:

| Step | What the code does | Done by |
|---|---|---|
| 1 | Loads and validates `movies.csv` (required columns, empty file, duplicate IDs) | Pandas |
| 2 | Maps the user's mood to genres (JSON) | Groq model `openai/gpt-oss-20b` |
| 3 | Shortlists movies by genre / language overlap, removes favourites and watched titles | Pandas |
| 4 | Ranks the top 20 and writes a reason + "why you may like it" | Groq model |
| 5 | Verifies every returned `movie_id` exists in the shortlist, then shows cards using CSV details | Pandas |

## 2. The bug I found
**Bug:** for some moods the app said *"Could not match that mood to a genre"* even though the catalogue has many suitable movies.

**Cause:** the first version of the mood prompt said *"Use common movie genre names"*. The AI replied with names such as **"Science Fiction"** and **"Suspense"**. The catalogue spells them **"sci-fi"**, **"mystery"** and **"thriller"**, so the code line
`mood_genres = {...} & set(catalogue_genres)` produced an empty set and the app stopped.

**How I found it:** while preparing my test cases (unusual moods), the mood-mapping step returned no usable genres. I printed the genres the AI returned, compared them with the 20 genres that exist in the CSV (`catalogue_genres`), and saw that the words did not match. Running `bug_demo.py` confirms it with numbers:

```
BEFORE (free text)       AI genres=['Science Fiction', 'Suspense']        matched genres=[]  movies=0
AFTER (catalogue list)   AI genres=['sci-fi', 'mystery', 'thriller']       matched genres=['mystery', 'sci-fi', 'thriller']  movies=71
```

## 3. The fix
**Before**
```python
mood_prompt = f"""... Choose genres. Use common movie genre names. ..."""
```
**After** (in `app.py`)
```python
catalogue_genres = sorted(set().union(*df["genres"].apply(split_values)))   # computed by Pandas

mood_prompt = f"""...
Choose 1 to 4 genres ONLY from this list: {catalogue_genres}
Do not recommend any movie titles.
"""

# safety net: keep only genres that really exist in the catalogue
mood_genres = {str(g).strip().lower() for g in raw_genres if str(g).strip()} & set(catalogue_genres)
if not mood_genres:
    st.warning("Could not match that mood to a genre. Try another mood word.")
    st.stop()
```
**Why it works:** the AI can only choose real catalogue genres, and the code still double-checks them, so an unusual mood can no longer silently produce zero results.

## 4. Second issue found in code review (optional improvement)
**Possible bug:** the check `str(item.get("movie_id")) in valid_ids` accepts an ID, but the verified item keeps the *original* value. If the AI returns the ID as a number (for example `101` instead of `"101"`), the later `isin()` lookup finds no row. I confirmed this with a small Pandas test: `isin([101])` on string IDs returns 0 rows.
**Suggested fix (one line):**
```python
verified.append({**item, "movie_id": movie_id})   # store the cleaned string ID
```


## 5. Files
- [`bug_demo.py`](./bug_demo.py) – runs offline and prints the before/after numbers above.
