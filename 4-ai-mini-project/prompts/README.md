# Prompts used in app.py
| File | Purpose | Temperature |
|---|---|---|
| `01_mood_to_genre_prompt.txt` | Maps the mood to genres (JSON), only from catalogue genres | 0.2 |
| `01_mood_to_genre_prompt_VERSION1_before.txt` | Original version before the improvement (for the re-test) | 0.2 |
| `02_ranking_prompt.txt` | Ranks the Pandas shortlist, gives reason + "why you may like it" | 0.3 |

Both prompts are sent to the Groq API with model `openai/gpt-oss-20b`. The AI never receives the full CSV – only the mood, the catalogue genre list and the top 20 shortlisted rows.
