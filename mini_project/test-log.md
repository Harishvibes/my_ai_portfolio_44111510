# Movie Recommendation Assistant – Test Log

## Project Information
- Project: AI-09 Movie Recommendation Assistant
- Technology: Python, Streamlit, Pandas, Groq API
- Model: openai/gpt-oss-20b
- Dataset: movies.csv (207 movie records)

## Test Cases

| Test No. | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Load the default movies.csv dataset | Dataset loads successfully | Dataset loaded successfully | PASS |
| 2 | Upload a valid CSV file | Movie data is displayed | Movie data displayed | PASS |
| 3 | Upload an invalid CSV without required columns | Clear validation error is displayed | To be tested | PENDING |
| 4 | Select a Feel-good mood | Recommendations match suitable genres | To be tested | PENDING |
| 5 | Select a Thrilling mood | Thriller-related movies are shortlisted | To be tested | PENDING |
| 6 | Enter favourite movie titles | System uses favourites to personalize recommendations | To be tested | PENDING |
| 7 | Enable exclude watched movies | Watched movies are not recommended | To be tested | PENDING |
| 8 | Enter a favourite movie not present in the catalogue | Application handles the unknown title without crashing | To be tested | PENDING |
| 9 | Enter an unusual custom mood | Application handles the mood without crashing | To be tested | PENDING |
| 10 | Dataset has fewer than 3 matching movies | Application displays available matches without inventing movies | To be tested | PENDING |

## Recommendation Validation
- Verify that recommended movie IDs exist in the supplied CSV.
- Verify that recommendations do not contain duplicate movies.
- Verify that recommendations are consistent with the shortlisted genres.
- Verify that the application does not invent movie titles.

## Prompt Improvement and Retesting

### Original Prompt
The original recommendation prompt asked the AI to select suitable movies from the supplied shortlist.

### Prompt Improvement
Added stricter instructions:
- Recommend only movie IDs from the supplied movie records.
- Never invent movie titles or IDs.
- Return fewer than 3 recommendations when fewer suitable movies exist.
- Explain why each movie matches the user's favourites.

### Retesting
To be completed after testing the updated prompt.

## Responsible AI and Security Checks
- Movie recommendations are restricted to the supplied CSV shortlist.
- Pandas performs filtering and dataset operations.
- The AI is used for mood mapping and recommendation ranking.
- Only necessary movie records are sent to the AI.
- API key is stored in secrets and is not committed to GitHub.
- No personal or confidential user data is used.

## Final Test Summary
- Total test cases: 10
- Passed: To be updated
- Failed: To be updated
- Pending: To be updated
