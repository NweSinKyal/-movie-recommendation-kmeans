# merge_movies.py
import pandas as pd
import os
import json

print("🔄 Starting movie dataset merge...")
all_movies = []

# 1. Korean Movies from KMDb
kmdb_path = 'dataset_downloads/kmdb_movies.csv'
if os.path.exists(kmdb_path):
    try:
        korean_df = pd.read_csv(kmdb_path, encoding='utf-8')
        korean_df['language'] = 'Korean'
        korean_df['country'] = 'South Korea'
        # Select relevant columns (adjust column names based on actual CSV)
        if 'title' in korean_df.columns:
            all_movies.append(korean_df[['title', 'director', 'genre', 'release_year', 'language', 'country']])
            print(f"✅ Added {len(korean_df)} Korean movies")
        else:
            print("⚠️ KMDb CSV has different columns, please check the file")
    except Exception as e:
        print(f"❌ Error reading KMDb file: {e}")
else:
    print("⚠️ Korean dataset not found")

# 2. Japanese Anime Movies
anime_path = 'dataset_downloads/top_100_anime_movie.csv'
if os.path.exists(anime_path):
    try:
        japanese_df = pd.read_csv(anime_path)
        japanese_df['language'] = 'Japanese'
        japanese_df['country'] = 'Japan'
        japanese_df['is_animation'] = True
        if 'title' in japanese_df.columns and 'year' in japanese_df.columns:
            japanese_df.rename(columns={'year': 'release_year'}, inplace=True)
            all_movies.append(japanese_df[['title', 'genre', 'release_year', 'language', 'country', 'is_animation']])
            print(f"✅ Added {len(japanese_df)} Japanese anime movies")
    except Exception as e:
        print(f"❌ Error reading anime file: {e}")
else:
    print("⚠️ Japanese anime dataset not found")

# 3. Chinese Movies from Douban
douban_json_path = 'dataset_downloads/DMR-Dataset/movies.json'
if os.path.exists(douban_json_path):
    try:
        with open(douban_json_path, 'r', encoding='utf-8') as f:
            movies_data = json.load(f)
        
        chinese_movies = []
        for movie_id, movie_info in movies_data.items():
            chinese_movies.append({
                'title': movie_info.get('movie_name', ''),
                'director': ', '.join(movie_info.get('directors', {}).values()) if movie_info.get('directors') else '',
                'genre': ', '.join(movie_info.get('genres', [])),
                'release_year': movie_info.get('release_times', '')[:4] if movie_info.get('release_times') else '',
                'language': 'Chinese',
                'country': 'China',
                'is_animation': '动画' in movie_info.get('genres', [])
            })
        
        chinese_df = pd.DataFrame(chinese_movies)
        if not chinese_df.empty:
            all_movies.append(chinese_df)
            print(f"✅ Added {len(chinese_df)} Chinese movies")
    except Exception as e:
        print(f"❌ Error reading Douban JSON: {e}")
else:
    print("⚠️ Douban dataset not found")

# 4. Condensed Movies Dataset
condensed_path = 'dataset_downloads/CondensedMovies/MovieMetadata/all_movies_metadata.csv'
if os.path.exists(condensed_path):
    try:
        condensed_df = pd.read_csv(condensed_path, nrows=3000)  # Take first 3000
        condensed_df['language'] = condensed_df.get('language', 'English').fillna('English')
        condensed_df['country'] = condensed_df.get('production_countries', 'USA').apply(
            lambda x: 'USA' if 'USA' in str(x) else 'International'
        )
        condensed_df['is_animation'] = condensed_df.get('genres', '').apply(
            lambda x: 'Animation' in str(x)
        )
        if 'title' in condensed_df.columns:
            condensed_df.rename(columns={'title': 'title'}, inplace=True)
            all_movies.append(condensed_df[['title', 'genres', 'release_year', 'language', 'country', 'is_animation']])
            print(f"✅ Added {len(condensed_df)} international movies")
    except Exception as e:
        print(f"❌ Error reading CondensedMovies: {e}")
else:
    print("⚠️ CondensedMovies dataset not found")

# 5. Burmese Movies (Manual entries)
burmese_movies = [
    ["The Only Mom", "Horror", 2019, "Burmese", "Myanmar", False, "https://www.youtube.com/watch?v=ByQyW6VXW8I"],
    ["Ta Kyi", "Drama", 2018, "Burmese", "Myanmar", False, ""],
    ["The River", "Drama", 2020, "Burmese", "Myanmar", False, ""],
    ["The Sun", "Drama", 2021, "Burmese", "Myanmar", False, ""],
    ["The Moon", "Romance", 2022, "Burmese", "Myanmar", False, ""],
    ["The Mountain", "Action", 2020, "Burmese", "Myanmar", False, ""],
    ["The City", "Crime", 2019, "Burmese", "Myanmar", False, ""],
    ["The Forest", "Horror", 2021, "Burmese", "Myanmar", False, ""],
    ["The Ocean", "Adventure", 2022, "Burmese", "Myanmar", False, ""],
    ["The Star", "Romance", 2023, "Burmese", "Myanmar", False, ""]
]

burmese_df = pd.DataFrame(burmese_movies, 
                         columns=['title', 'genre', 'release_year', 'language', 'country', 'is_animation', 'trailer_url'])
all_movies.append(burmese_df)
print(f"✅ Added {len(burmese_df)} Burmese movies")

# Combine all dataframes
if all_movies:
    final_df = pd.concat(all_movies, ignore_index=True, sort=False)
    
    # Remove duplicates based on title
    original_count = len(final_df)
    final_df = final_df.drop_duplicates(subset=['title'], keep='first')
    
    print("\n📊 **FINAL DATASET STATISTICS**")
    print("="*50)
    print(f"Total movies: {len(final_df)}")
    print(f"Duplicates removed: {original_count - len(final_df)}")
    
    print("\n📈 **Language Distribution:**")
    if 'language' in final_df.columns:
        lang_counts = final_df['language'].value_counts()
        for lang, count in lang_counts.items():
            print(f"  • {lang}: {count} movies")
    
    # Save to CSV
    output_path = 'data/raw/movies.csv'
    os.makedirs('data/raw', exist_ok=True)
    final_df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"\n✅ Successfully saved to: {output_path}")
    
    # Show sample
    print("\n🎬 **Sample Movies by Language:**")
    for lang in ['Korean', 'Japanese', 'Chinese', 'Burmese', 'English']:
        sample = final_df[final_df['language'] == lang].head(2)
        if not sample.empty:
            print(f"\n{lang}:")
            for _, row in sample.iterrows():
                year = row.get('release_year', 'N/A')
                print(f"  • {row['title']} ({year})")
else:
    print("❌ No datasets found! Please download the required CSV files.")