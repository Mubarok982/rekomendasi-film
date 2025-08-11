import pandas as pd
import requests
import time
import os
from dotenv import load_dotenv

# Load file .env
load_dotenv()

# Ambil API key
tmdb_api_key = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3/search/movie"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

# Baca file CSV
df = pd.read_csv("movies.csv")

def get_poster_url(title):
    try:
        params = {
            "api_key": TMDB_API_KEY,
            "query": title
        }
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data["results"]:
            poster_path = data["results"][0].get("poster_path")
            if poster_path:
                return IMAGE_BASE_URL + poster_path
    except Exception as e:
        print(f"Error untuk {title}: {e}")
    return None

# Isi kolom poster_url kalau kosong
for i, row in df.iterrows():
    if pd.isna(row.get("poster_url")) or row["poster_url"] == "":
        poster = get_poster_url(row["title"])
        if poster:
            df.at[i, "poster_url"] = poster
            print(f"✅ Poster ditemukan untuk {row['title']}")
        else:
            print(f"❌ Poster tidak ditemukan untuk {row['title']}")
        time.sleep(0.25)  # Hindari spam API

# Simpan ke CSV baru
df.to_csv("movies_with_posters.csv", index=False)
print("✅ Semua poster berhasil diupdate!")
