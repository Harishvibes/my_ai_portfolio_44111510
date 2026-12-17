# Productivity Sample 1 – AI-Made Summary

**Source text summarised:** the T.I.M.E. assignment brief "AI-09 Movie Recommendation Assistant" (2 pages).
**Prompt used:** "Summarise this assignment brief in 120 words for a student: objective, dataset, what the AI must do, the critical rule, and what must be submitted. Use only the text given."

## Summary
The AI-09 mini-project asks me to build a **Movie Recommendation Assistant** with Streamlit, Pandas and the Groq API. The user enters favourite movies and a mood; Pandas shortlists movies from `movies.csv` (at least 150 rows with 7 given columns) by genre and language overlap, and the AI ranks them and explains each pick. The app shows the top 5 as cards and can exclude watched titles. **Critical rule:** recommendations must come only from the shortlisted CSV rows; if fewer than 3 match, say so. The API key must stay in secrets. Submission needs the GitHub repo (app, sample CSV, prompts, `.env.example`), a Streamlit Cloud link, 10+ tests in `test-log.md`, one prompt improvement and a full README.

## What I verified
- Checked every number (150 rows, 7 columns, top 5, fewer than 3, 10 tests) against the PDF – all match.
- Checked the summary does not add requirements that are not in the brief.
- Confirmed the 7 column names with my own `movies.csv` (movie_id, title, language, genres, year, rating, plot).
