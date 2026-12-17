# 5 – Reflection

**Name:** Harish Kumar V  **Course:** Generative AI Module – SIST Phase 3 Technical Training

## What AI did well
- Wrote a complete first version of the Streamlit app and a 207-movie dataset quickly when each request was small and clear.
- Produced calm, well-structured replies in the support-desk test; Gemini scored highest on tone (5/5) and policy-following (5/5).
- Followed a strict JSON format and a "use only these movies" rule well once I gave it the allowed list.

## Where AI failed
- **Too much in one prompt:** the one-shot prompt made the AI miss some dataset columns.
- **Hallucinated sources:** AI tools gave research-paper links that look real but must be checked one by one (see my hallucination log).
- **Wrong vocabulary:** it answered "Science Fiction" and "Suspense" when my data used "sci-fi" and "mystery", so the app found 0 movies until I gave it the allowed genre list.
- **Uneven quality across tools:** the same expense-split prompt scored from 3 to 5 depending on the tool.
- Its dataset is synthetic, so facts like ratings cannot be trusted without checking; it also did not include any Kannada movies although I asked.

## What I learned
- A good prompt has a role, context, rules and a fixed output format.
- Split big tasks into smaller prompts and check each result.
- Never trust AI output blindly – verify with code (Pandas for counts and filters) and with the real source.
- Give the AI the exact allowed values when my code needs exact values, and validate its answer afterwards.
- Testing with unusual inputs finds problems that normal demos hide, and an improvement must be re-tested and reported honestly.
- Protect secrets (API key in Streamlit secrets, `.env` in `.gitignore`) and never send personal data to a public AI tool.

## What I will do differently
- Break requirements into steps before prompting, and write the test cases first.
- Open and verify every link, number and name an AI gives me before using it.
- Verify the dataset with a small Pandas check and spot-check facts from a trusted source.
- Record before/after results for every prompt change, even when it did not help.
- Keep commits small and meaningful so my history shows my own work.
