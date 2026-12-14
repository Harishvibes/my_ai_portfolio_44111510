
import os
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from groq import Groq, APIError, RateLimitError


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Movie Recommendation Assistant",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommendation Assistant")
st.write("Discover movies based on your mood and favourite films.")

st.divider()

# ---------------- CONFIGURATION ----------------

MODEL = "openai/gpt-oss-20b"

REQUIRED_COLUMNS = [
    "movie_id",
    "title",
    "language",
    "genres",
    "year",
    "rating",
    "plot"
]

# ---------------- API KEY ----------------

def load_local_env():
    """Load environment variables from the local .env file if present."""
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.is_file():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if key.startswith("export "):
            key = key[7:].strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]
        if key and key not in os.environ:
            os.environ[key] = value


def load_local_secret(key):
    """Read a secret from the local .streamlit/secrets.toml next to app.py."""
    secrets_path = Path(__file__).resolve().parent / ".streamlit" / "secrets.toml"
    if not secrets_path.is_file():
        return None

    try:
        import tomllib
        data = tomllib.loads(secrets_path.read_text(encoding="utf-8"))
        value = data.get(key)
        return str(value).strip() if value else None
    except Exception:
        return None


load_local_env()

try:
    API_KEY = st.secrets.get("GROQ_API_KEY")
except Exception:
    API_KEY = None

API_KEY = (
    API_KEY
    or load_local_secret("GROQ_API_KEY")
    or os.getenv("GROQ_API_KEY")
)

if isinstance(API_KEY, str):
    API_KEY = API_KEY.strip()

if not API_KEY or API_KEY == "your_groq_api_key_here":
    API_KEY = None

if not API_KEY:
    st.error(
        "Groq API key not found. Configure "
        ".streamlit/secrets.toml or your .env environment."
    )
    st.stop()

client = Groq(api_key=API_KEY)


# ---------------- DATASET LOADING ----------------

st.header("1. Movie Dataset")

use_sample = st.checkbox(
    "Load project movies.csv automatically",
    value=True
)

uploaded_file = st.file_uploader(
    "Upload your movie CSV file",
    type=["csv"]
)

df = None

DEFAULT_DATASET_PATH = Path(__file__).resolve().parent / "data" / "movies.csv"

try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    elif use_sample:
        df = pd.read_csv(DEFAULT_DATASET_PATH)

except Exception as error:
    st.error(f"Unable to read CSV file: {error}")
    st.stop()

if df is None:
    st.info("Upload a CSV file or select the automatic dataset option.")
    st.stop()

if df.empty:
    st.error("The uploaded CSV file is empty.")
    st.stop()

# ---------------- VALIDATION ----------------

missing_columns = [
    column for column in REQUIRED_COLUMNS
    if column not in df.columns
]

if missing_columns:
    st.error(
        f"Missing required columns: {', '.join(missing_columns)}"
    )
    st.stop()

# Clean essential fields
df = df.copy()

for column in ["movie_id", "title", "language", "genres", "plot"]:
    df[column] = df[column].fillna("").astype(str).str.strip()

df["year"] = pd.to_numeric(df["year"], errors="coerce")
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

df = df[
    (df["movie_id"] != "") &
    (df["title"] != "") &
    (df["genres"] != "")
].copy()

if df.empty:
    st.error("No valid movie records were found.")
    st.stop()

if df["movie_id"].duplicated().any():
    st.error("Duplicate movie IDs found. Please correct the CSV.")
    st.stop()

st.success(f"Successfully loaded {len(df)} movies.")

st.subheader("Dataset Preview")
st.dataframe(df)

# ---------------- USER INPUT ----------------

st.divider()
st.header("2. Your Movie Preferences")

favourites_input = st.text_input(
    "Enter your favourite movies (comma separated)",
    placeholder="Example: Inception, Interstellar, The Dark Knight"
)

mood = st.selectbox(
    "Select your current mood",
    [
        "Feel-good",
        "Thrilling",
        "Romantic",
        "Emotional",
        "Funny",
        "Adventurous",
        "Relaxing",
        "Custom"
    ]
)

custom_mood = ""

if mood == "Custom":
    custom_mood = st.text_input("Describe your mood")

exclude_watched = st.checkbox(
    "Exclude already-watched movies",
    value=True
)

watched_input = st.text_input(
    "Enter watched movie titles (comma separated)",
    placeholder="Example: Titanic, Avatar"
)

# ---------------- HELPER FUNCTIONS ----------------

def split_values(value):
    return {
        item.strip().lower()
        for item in str(value).split("|")
        if item.strip()
    }


def split_titles(value):
    return [
        item.strip()
        for item in value.split(",")
        if item.strip()
    ]


def parse_json_response(response_text):
    if not response_text or not str(response_text).strip():
        raise ValueError("AI returned an empty response.")

    text = str(response_text).strip()

    if text.startswith("```"):
        text = text.split("\n", 1)[-1]
        if text.endswith("```"):
            text = text[:-3]
        text = text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end > start:
            return json.loads(text[start : end + 1])
        raise


# ---------------- RESPONSIBLE AI ----------------

st.caption(
    "Responsible AI: Recommendations are restricted to the "
    "uploaded movie catalogue. Movie details are taken from the "
    "CSV dataset. AI-generated explanations do not add plot spoilers."
)


# ---------------- RECOMMENDATION BUTTON ----------------

if st.button("🎬 Get My Recommendations", type="primary"):

    if not favourites_input.strip():
        st.warning("Please enter at least one favourite movie.")

    elif mood == "Custom" and not custom_mood.strip():
        st.warning("Please describe your mood.")

    else:

        try:
            favourites = split_titles(favourites_input)
            watched = split_titles(watched_input)

            # Find favourite movies using Pandas
            favourite_rows = df[
                df["title"].str.lower().isin(
                    [title.lower() for title in favourites]
                )
            ]

            favourite_genres = set()
            favourite_languages = set()

            for _, row in favourite_rows.iterrows():
                favourite_genres.update(
                    split_values(row["genres"])
                )
                favourite_languages.add(
                    row["language"].lower()
                )

            if favourite_rows.empty:
                st.info(
                    "Your favourite movies were not found "
                    "in this catalogue. Mood-based filtering will be used."
                )

            # ---------------- STEP 1: AI MOOD MAPPING ----------------

            st.subheader("Understanding your mood...")

            actual_mood = (
                custom_mood if mood == "Custom" else mood
            )

            catalogue_genres = sorted(
                set().union(*df["genres"].apply(split_values))
            )

            mood_prompt = f"""
You are a movie mood classification assistant.

Map the user's mood to suitable movie genres.

Mood: {actual_mood}

Return ONLY valid JSON in this exact format:
{{"genres": ["genre1", "genre2", "genre3"]}}

Choose 1 to 4 genres ONLY from this list: {catalogue_genres}
Do not recommend any movie titles.
"""

            mood_response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Return only valid JSON."
                    },
                    {
                        "role": "user",
                        "content": mood_prompt
                    }
                ],
                temperature=0.2
            )

            mood_data = parse_json_response(
                mood_response.choices[0].message.content or ""
            )

            raw_genres = mood_data.get("genres", []) if isinstance(mood_data, dict) else []
            mood_genres = {
                str(g).strip().lower()
                for g in raw_genres
                if str(g).strip()
            } & set(catalogue_genres)

            if not mood_genres:
                st.warning("Could not match that mood to a genre. Try another mood word.")
                st.stop()

            st.write("Mood genres:", ", ".join(sorted(mood_genres)))

            # ---------------- STEP 2: PANDAS FILTERING ----------------

            st.subheader("Shortlisting movies...")

            candidates = df.copy()

            candidates["genre_set"] = candidates["genres"].apply(
                split_values
            )

            # First shortlist by mood genre overlap
            candidates = candidates[
                candidates["genre_set"].apply(
                    lambda genres: bool(genres & mood_genres)
                )
            ].copy()

            # Use favourite movie genre/language overlap
            if favourite_genres or favourite_languages:

                candidates = candidates[
                    candidates.apply(
                        lambda row:
                        bool(row["genre_set"] & favourite_genres)
                        or row["language"].lower() in favourite_languages,
                        axis=1
                    )
                ].copy()

            # Exclude favourite movies
            candidates = candidates[
                ~candidates["title"].str.lower().isin(
                    [title.lower() for title in favourites]
                )
            ]

            # Exclude watched movies when selected
            if exclude_watched:
                candidates = candidates[
                    ~candidates["title"].str.lower().isin(
                        [title.lower() for title in watched]
                    )
                ]

            if candidates.empty:
                st.warning(
                    "No movies match your preferences. "
                    "Try another mood or different favourite movies."
                )
                st.stop()

            st.success(
                f"{len(candidates)} movies shortlisted using Pandas."
            )

            # ---------------- STEP 3: GROQ RANKING ----------------

            st.subheader("Generating recommendations...")

            # Send only required shortlisted fields
            prompt_columns = [
                "movie_id",
                "title",
                "language",
                "genres",
                "year",
                "rating",
                "plot"
            ]

            # Rank with Pandas (genre overlap, then rating) and keep the best 20
            candidates["overlap"] = candidates["genre_set"].apply(
                lambda g: 2 * len(g & mood_genres) + len(g & favourite_genres)
            )
            candidates = candidates.sort_values(
                ["overlap", "rating"], ascending=False
            ).head(20)
            shortlist = candidates[prompt_columns]
            shortlist = shortlist.astype(object).where(pd.notna(shortlist), None)

            movie_records = shortlist.to_dict(orient="records")

            ranking_prompt = f"""
You are a movie recommendation assistant.

User's favourite movies: {favourites}
User's mood: {actual_mood}
Mood genres: {list(mood_genres)}

Here are the ONLY movies you may recommend:
{json.dumps(movie_records, ensure_ascii=False)}

Choose up to 5 suitable movies from these records.

STRICT RULES:
1. Recommend ONLY movie IDs in the supplied records.
2. Never invent movie titles or IDs.
3. Do not change movie details.
4. Give one short recommendation reason per movie.
5. Explain why the user may like it based on their favourites.
6. Do not reveal spoilers beyond the supplied plot.
7. Return fewer than 3 if fewer suitable movies exist.

Return ONLY valid JSON in this format:

{{
  "recommendations": [
    {{
      "movie_id": "EXACT_ID",
      "reason": "One-line recommendation reason",
      "why_you_may_like_it": "Connection to favourite movies"
    }}
  ]
}}
"""

            ai_response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Return only valid JSON. Never invent movie IDs."
                    },
                    {
                        "role": "user",
                        "content": ranking_prompt
                    }
                ],
                temperature=0.3
            )

            result = parse_json_response(
                ai_response.choices[0].message.content or ""
            )

            recommendations = (
                result.get("recommendations")
                if isinstance(result, dict)
                else None
            )

            if not isinstance(recommendations, list):
                st.error("AI returned an invalid recommendation format.")
                st.stop()

            # ---------------- STEP 4: VERIFY AI OUTPUT ----------------

            valid_ids = set(candidates["movie_id"])

            verified = []
            seen_ids = set()

            for item in recommendations:

                if not isinstance(item, dict):
                    continue

                movie_id = str(item.get("movie_id", ""))

                if movie_id not in valid_ids:
                    continue

                if movie_id in seen_ids:
                    continue

                seen_ids.add(movie_id)
                verified.append(item)

                if len(verified) == 5:
                    break

            if not verified:
                st.error(
                    "AI did not return any valid shortlisted movie IDs."
                )
                st.stop()

            # Retrieve original details from CSV, never from AI
            final_movies = candidates[
                candidates["movie_id"].isin(
                    [item["movie_id"] for item in verified]
                )
            ].set_index("movie_id")

            # ---------------- STEP 5: DISPLAY ----------------

            st.divider()
            st.header("🍿 Your Top Movie Recommendations")

            st.write(
                f"Showing {len(verified)} verified recommendations."
            )

            if len(candidates) < 3:
                st.info(
                    "Fewer than 3 suitable movies matched your preferences. "
                    "Showing only the available matches."
                )

            for index, item in enumerate(verified, start=1):

                movie = final_movies.loc[item["movie_id"]]

                with st.container(border=True):

                    st.subheader(
                        f"{index}. 🎬 {movie['title']}"
                    )

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Release Year",
                        str(int(movie["year"]))
                        if pd.notna(movie["year"]) else "N/A"
                    )

                    col2.metric(
                        "Rating",
                        f"{movie['rating']}/10"
                        if pd.notna(movie["rating"]) else "N/A"
                    )

                    col3.metric(
                        "Language",
                        movie["language"] or "N/A"
                    )

                    st.write("**Genres:**", movie["genres"])

                    st.write("**Plot:**", movie["plot"])

                    st.write("**Why we recommend it:**")
                    st.write(item.get("reason", "No reason provided."))

                    st.write("**Why you may like it:**")
                    st.write(
                        item.get(
                            "why_you_may_like_it",
                            "No explanation provided."
                        )
                    )

        except RateLimitError:
            st.error("Groq rate limit reached. Wait one minute and try again.")

        except APIError:
            st.error("Could not reach Groq. Check your API key and try again.")

        except ValueError:
            st.error("The AI reply was not valid. Please try again.")

        except Exception:
            st.error(
                "Something went wrong while generating "
                "recommendations. Please try again."
            )
