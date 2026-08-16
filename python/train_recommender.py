import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
import os

print("Building Netflix Movie Recommendation System Pipeline...")

# 1. Generate Synthetic Netflix Dataset
np.random.seed(42)
n_samples = 1000

genres = ["Sci-Fi Thriller", "Action Comedy", "Romantic Drama", "Crime Documentary", "Animation Family", "Horror Mystery"]
directors = ["Christopher Nolan", "Quentin Tarantino", "Martin Scorsese", "Greta Gerwig", "Denis Villeneuve", "Bong Joon-ho"]

movie_titles = [f"Movie Title {i}" for i in range(1, n_samples + 1)]
selected_genres = np.random.choice(genres, n_samples)
selected_directors = np.random.choice(directors, n_samples)
release_years = np.random.randint(2000, 2026, n_samples)
ratings = np.round(np.random.uniform(5.5, 9.6, n_samples), 1)
durations = np.random.randint(85, 175, n_samples)

df = pd.DataFrame({
    "show_id": [f"NF-{i:05d}" for i in range(1, n_samples + 1)],
    "title": movie_titles,
    "genre": selected_genres,
    "director": selected_directors,
    "release_year": release_years,
    "user_rating": ratings,
    "duration_min": durations,
    "tags": [f"{g} {d} movie released in {y}" for g, d, y in zip(selected_genres, selected_directors, release_years)]
})

os.makedirs("../data", exist_ok=True)
os.makedirs("../excel", exist_ok=True)

df.to_csv("../data/netflix_recommendation_dataset.csv", index=False)
print("Saved dataset to ../data/netflix_recommendation_dataset.csv")

# 2. Build Content-Based Cosine Similarity Matrix
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df['tags'])

cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

def get_recommendations(title, cosine_sim=cosine_sim):
    idx = df[df['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:6]
    movie_indices = [i[0] for i in sim_scores]
    return df['title'].iloc[movie_indices].tolist()

recs = get_recommendations("Movie Title 1")
print(f"Top 5 Similar Movies for 'Movie Title 1': {recs}")

# 3. Export Excel Summary
wb = openpyxl.Workbook()
ws1 = wb.active
ws1.title = "Netflix Content Summary"
ws1.views.sheetView[0].showGridLines = True

ws1.merge_cells('A1:E2')
banner = ws1['A1']
banner.value = "NETFLIX MOVIE RECOMMENDATION & CONTENT ANALYTICS"
banner.font = Font(name='Calibri', size=16, bold=True, color='FFFFFF')
banner.fill = PatternFill(start_color='E50914', end_color='E50914', fill_type='solid')
banner.alignment = Alignment(horizontal='center', vertical='center')

kpis = [
    ("Total Catalog Titles", len(df), "#,##0"),
    ("Average User Rating", f"{df['user_rating'].mean():.2f} / 10", "0.00"),
    ("Average Movie Duration", f"{df['duration_min'].mean():.0f} mins", "0"),
    ("Top Rated Genre", df.groupby('genre')['user_rating'].mean().idxmax(), "@"),
    ("Recommender Model Type", "TF-IDF + Cosine Similarity", "@")
]

ws1.cell(row=4, column=1, value="Analytics Metric").font = Font(bold=True)
ws1.cell(row=4, column=2, value="Value").font = Font(bold=True)

for idx, (metric, val, fmt) in enumerate(kpis, start=5):
    c1 = ws1.cell(row=idx, column=1, value=metric)
    c2 = ws1.cell(row=idx, column=2, value=val)
    c1.font = Font(size=11)
    c2.font = Font(size=11, bold=True)

wb.save("../excel/Netflix_Recommendation_Report.xlsx")
print("Saved Excel report to ../excel/Netflix_Recommendation_Report.xlsx")
print("Project 5 Python Script Completed Successfully!")
