import pandas as pd
import pickle
from fuzzywuzzy import process

# 📥 Load movie data and similarity matrix
df = pd.read_csv("/Users/dhruvkapur/Documents/Dhruv/PlayPicks/data/intermediate/movies_merged.csv")
with open("/Users/dhruvkapur/Documents/Dhruv/PlayPicks/data/intermediate/similarity_matrix.pkl", "rb") as f:
    cosine_sim = pickle.load(f)

# 🔎 Title to index mapping for similarity lookup
title_to_index = pd.Series(df.index, index=df['title'].str.lower())

# 🎯 Movie-based recommendation (Cosine Similarity)
# def recommend_movies(input_title, top_n=10):
#     input_title = input_title.lower()

#     # ✅ Fuzzy match if title not directly found
#     if input_title not in title_to_index:
#         print(f"❓ '{input_title}' not found. Searching for close match...")
#         best_match, score = process.extractOne(input_title, title_to_index.index)
#         if score >= 70:
#             print(f"🔁 Using closest match: {best_match.title()} (Score: {score})")
#             input_title = best_match
#         else:
#             print("🚫 No similar movie found.")
#             return pd.DataFrame()

#     idx = title_to_index[input_title]
#     sim_scores = list(enumerate(cosine_sim[idx]))
#     sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

#     top_indices = [i[0] for i in sim_scores[1:top_n+1]]

#     return df.loc[top_indices, [
#         'title', 'poster_url', 'vote_average', 'mood_label',
#         'is_on_netflix', 'is_on_prime', 'is_on_hulu', 'is_on_hotstar',
#         'recommendation_tooltip', 'review_snippets'
#     ]]

def recommend_movies(input_title, top_n=10):
    input_title = input_title.lower()

    # ✅ Fuzzy match if title not directly found
    if input_title not in title_to_index:
        print(f"❓ '{input_title}' not found. Searching for close match...")
        best_match, score = process.extractOne(input_title, title_to_index.index)
        if score >= 70:
            print(f"🔁 Using closest match: {best_match.title()} (Score: {score})")
            input_title = best_match
        else:
            print("🚫 No similar movie found.")
            return pd.DataFrame()

    idx = title_to_index[input_title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    # 🚩 First movie: the queried movie itself
    result_indices = [idx]  # start with the queried movie itself

    # 🚩 Then similar movies (skip self)
    similar_indices = [i[0] for i in sim_scores[1:top_n+1]]
    result_indices.extend(similar_indices)

    # 🚩 Columns to return
    columns = [
        'title',
        'release_date',
        'runtime',
        'genres',
        'original_language',
        'vote_average',
        'vote_count',
        'top_cast',
        'director',
        'poster_url',
        'is_on_netflix',
        'is_on_prime',
        'is_on_hulu',
        'is_on_hotstar',
        'mood_label',
        'Certificate',
        'Rating',
        'Review Count',
        'Description',
        'Review',
        'is_hidden_gem',
        'is_highly_praised',
        'is_audience_favorite',
        'recommendation_tooltip',
        'review_snippets'
    ]

    return df.loc[result_indices, columns].reset_index(drop=True)

# 🎬 Mood + Filters Based Recommendation
def recommend_by_mood(
    mood_label,
    genres=None,
    language=None,
    min_rating=6.5,
    min_runtime=60,
    max_runtime=180,
    platforms=None,
    positive_sentiment_only=False,
    top_n=10
):
    print("Available moods in dataset:", df["mood_label"].dropna().unique())
    filtered = df.copy()
    print(f"\n🔍 Starting with {len(filtered)} movies")

    # 1. Mood filter (partial match)
    if mood_label:
        print(f"🧠 Mood filter (partial match): {mood_label}")
        mood_parts = [part.strip().lower() for part in mood_label.split('+')]
        filtered = filtered[filtered["mood_label"].apply(
            lambda x: any(part in x.lower() for part in mood_parts if isinstance(x, str))
        )]
        print(f"✅ After mood filter: {len(filtered)}")

    # 2. Genre filter
    if genres:
        if isinstance(genres, str):
            genres = [genres]
        print(f"🎬 Genre filter: {genres}")
        filtered = filtered[filtered["genres"].apply(
            lambda g: any(genre.lower() in g.lower() for genre in genres if isinstance(g, str))
        )]
        print(f"✅ After genre filter: {len(filtered)}")

    # 3. Language filter
    if language:
        if "original_language" in filtered.columns:
            print(f"🗣️ Language filter: {language}")
            filtered = filtered[filtered["original_language"] == language]
            print(f"✅ After language filter: {len(filtered)}")
        else:
            print("⚠️ Skipping language filter — 'original_language' not in data")

    # 4. Runtime filter
    if "runtime" in filtered.columns:
        print(f"⏱️ Runtime filter: {min_runtime} to {max_runtime}")
        filtered = filtered[(filtered["runtime"] >= min_runtime) & (filtered["runtime"] <= max_runtime)]
        print(f"✅ After runtime filter: {len(filtered)}")
    else:
        print("⚠️ 'runtime' column not found")

    # 5. Platform filters
    if platforms:
        for platform in platforms:
            col = f"is_on_{platform.lower()}"
            if col in filtered.columns:
                prev_count = len(filtered)
                filtered = filtered[filtered[col] == True]
                print(f"📺 After platform {platform} ({col}): {len(filtered)} (was {prev_count})")
            else:
                print(f"⚠️ Platform column '{col}' not found")

    # 6. Sentiment filter
    if positive_sentiment_only:
        if "vader_label" in filtered.columns:
            filtered = filtered[filtered["vader_label"] == "positive"]
            print(f"💬 After sentiment filter: {len(filtered)}")
        else:
            print("⚠️ 'vader_label' not in data — skipping sentiment filter")

    # 7. Rating filter
    if "vote_average" in filtered.columns:
        print(f"⭐ Rating filter: vote_average >= {min_rating}")
        filtered = filtered[filtered["vote_average"] >= min_rating]
        print(f"✅ After rating filter: {len(filtered)}")

    if filtered.empty:
        print("❌ No movies remaining after filtering!")
        return pd.DataFrame()

    output_cols = [
        'title',
        'release_date',
        'runtime',
        'genres',
        'original_language',
        'vote_average',
        'vote_count',
        'top_cast',
        'director',
        'poster_url',
        'is_on_netflix',
        'is_on_prime',
        'is_on_hulu',
        'is_on_hotstar',
        'mood_label',
        'Certificate',
        'Rating',
        'Review Count',
        'Description',
        'Review',
        'is_hidden_gem',
        'is_highly_praised',
        'is_audience_favorite',
        'recommendation_tooltip',
        'review_snippets'
    ]
    output_cols = [col for col in output_cols if col in filtered.columns]

    return filtered[output_cols].sort_values(by="vote_average", ascending=False).head(top_n).reset_index(drop=True)

# 🆕 Fetch exact movie data by title (for watchlist)
def get_movie_by_title(title: str) -> dict | None:
    row = df[df["title"].str.lower() == title.lower()]
    if row.empty:
        return None
    row = row.iloc[0]
    return row[[
        'title',
        'release_date',
        'runtime',
        'genres',
        'original_language',
        'vote_average',
        'vote_count',
        'top_cast',
        'director',
        'poster_url',
        'is_on_netflix',
        'is_on_prime',
        'is_on_hulu',
        'is_on_hotstar',
        'mood_label',
        'Certificate',
        'Rating',
        'Review Count',
        'Description',
        'Review',
        'is_hidden_gem',
        'is_highly_praised',
        'is_audience_favorite',
        'recommendation_tooltip',
        'review_snippets'
    ]].to_dict()

# ✅ Local test
if __name__ == "__main__":
    sample_titles = ["Avatar", "John Wick", "harry poter", "Dark Knight", "Spectre"]
    for title in sample_titles:
        print(f"\n🎬 Recommendations for: {title}")
        print(recommend_movies(title))