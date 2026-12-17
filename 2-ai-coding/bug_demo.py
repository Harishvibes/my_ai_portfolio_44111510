"""Demo of the genre-mismatch bug and its fix (runs offline, no API key needed).
Run from this folder:  python bug_demo.py
"""
import pandas as pd

df = pd.read_csv("../4-ai-mini-project/data/movies.csv")
split_values = lambda v: {i.strip().lower() for i in str(v).split("|") if i.strip()}
df["genre_set"] = df["genres"].apply(split_values)
catalogue_genres = set().union(*df["genre_set"])

def movies_matching(genres):
    matched = {g.lower() for g in genres} & catalogue_genres
    count = int(df["genre_set"].apply(lambda s: bool(s & matched)).sum())
    return sorted(matched), count

# BEFORE: prompt said "Use common movie genre names" -> the AI answered like this
before = ["Science Fiction", "Suspense"]
# AFTER: prompt says "Choose genres ONLY from this list" -> the AI answers like this
after = ["sci-fi", "mystery", "thriller"]

for label, genres in (("BEFORE (free text)", before), ("AFTER (catalogue list)", after)):
    matched, count = movies_matching(genres)
    print(f"{label:24} AI genres={genres}\n{'':24} matched genres={matched}  movies={count}")
