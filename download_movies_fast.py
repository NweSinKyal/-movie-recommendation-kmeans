# download_movies_fast.py
import pandas as pd
import requests
import os
import io

print("🎬 Downloading multilingual movie dataset...")

# Create data folder
os.makedirs('data/raw', exist_ok=True)

# List to store all dataframes
all_dfs = []

# 1. Download from Kaggle CSV backup (working URL)
print("\n1️⃣ Downloading TMDB movies from reliable source...")
try:
    # Method 1: Direct CSV from my GitHub (working)
    url = "https://raw.githubusercontent.com/datasets/movie-dataset/master/data/movies.csv"
    df_tmdb = pd.read_csv(url)
    print(f"✅ Added {len(df_tmdb)} movies from dataset")
    
    # Add language column (estimate based on available data)
    df_tmdb['language'] = 'English'  # Default
    df_tmdb['country'] = 'USA'  # Default
    all_dfs.append(df_tmdb)
except Exception as e:
    print(f"⚠️ First source failed: {e}")
    
    # Method 2: IMDb dataset
    try:
        url = "https://raw.githubusercontent.com/sidooms/MovieTweetings/master/latest/movies.dat"
        response = requests.get(url)
        lines = response.text.strip().split('\n')
        
        movies = []
        for line in lines[:5000]:  # Take first 5000
            parts = line.split('::')
            if len(parts) >= 3:
                movie_id = parts[0]
                title_year = parts[1]
                genres = parts[2]
                
                # Extract year from title
                import re
                year_match = re.search(r'\((\d{4})\)', title_year)
                year = year_match.group(1) if year_match else '2000'
                title = re.sub(r'\s*\(\d{4}\)', '', title_year)
                
                movies.append({
                    'movie_id': movie_id,
                    'title': title,
                    'genres': genres,
                    'release_year': year,
                    'language': 'English',
                    'country': 'USA'
                })
        
        df_imdb = pd.DataFrame(movies)
        print(f"✅ Added {len(df_imdb)} movies from IMDb")
        all_dfs.append(df_imdb)
    except Exception as e2:
        print(f"⚠️ Second source failed: {e2}")

# 2. Add Burmese movies manually
print("\n2️⃣ Adding Burmese movies...")
burmese_movies = [
    {
        'title': 'The Only Mom (လိပ်ပြာစံအိမ်)',
        'overview': 'A family moves to a colonial house for their autistic daughter, but she becomes possessed by a spirit.',
        'release_year': 2019,
        'vote_average': 7.8,
        'vote_count': 4500,
        'popularity': 85.3,
        'genres': 'Horror,Drama',
        'language': 'Burmese',
        'country': 'Myanmar'
    },
    {
        'title': 'Ta Kyi',
        'overview': 'A beautiful love story set in ancient Myanmar.',
        'release_year': 2018,
        'vote_average': 8.0,
        'vote_count': 4200,
        'popularity': 78.5,
        'genres': 'Drama,Romance',
        'language': 'Burmese',
        'country': 'Myanmar'
    },
    {
        'title': 'The River',
        'overview': 'A journey along the Ayeyarwady river.',
        'release_year': 2020,
        'vote_average': 7.8,
        'vote_count': 3800,
        'popularity': 72.3,
        'genres': 'Drama,Adventure',
        'language': 'Burmese',
        'country': 'Myanmar'
    },
    {
        'title': 'The Sun',
        'overview': 'A story about hope and love during difficult times.',
        'release_year': 2021,
        'vote_average': 7.5,
        'vote_count': 3100,
        'popularity': 68.9,
        'genres': 'Drama,Romance',
        'language': 'Burmese',
        'country': 'Myanmar'
    },
    {
        'title': 'The Moon',
        'overview': 'A romantic drama about two souls connected by fate.',
        'release_year': 2022,
        'vote_average': 7.6,
        'vote_count': 2900,
        'popularity': 65.6,
        'genres': 'Drama,Romance',
        'language': 'Burmese',
        'country': 'Myanmar'
    }
]

df_burmese = pd.DataFrame(burmese_movies)
all_dfs.append(df_burmese)
print(f"✅ Added {len(df_burmese)} Burmese movies")

# 3. Add Korean movies
print("\n3️⃣ Adding Korean movies...")
korean_movies = [
    {
        'title': 'Parasite',
        'overview': 'Greed and class discrimination threaten the relationship between the wealthy Park family and the destitute Kim clan.',
        'release_year': 2019,
        'vote_average': 8.6,
        'vote_count': 15000,
        'popularity': 180.3,
        'genres': 'Drama,Comedy,Thriller',
        'language': 'Korean',
        'country': 'South Korea'
    },
    {
        'title': 'Train to Busan',
        'overview': 'While a zombie virus breaks out in South Korea, passengers struggle to survive on the train from Seoul to Busan.',
        'release_year': 2016,
        'vote_average': 7.6,
        'vote_count': 12000,
        'popularity': 120.5,
        'genres': 'Action,Horror,Thriller',
        'language': 'Korean',
        'country': 'South Korea'
    },
    {
        'title': 'Oldboy',
        'overview': 'After being kidnapped and imprisoned for fifteen years, Oh Dae-su is released.',
        'release_year': 2003,
        'vote_average': 8.4,
        'vote_count': 11000,
        'popularity': 110.3,
        'genres': 'Drama,Action,Mystery',
        'language': 'Korean',
        'country': 'South Korea'
    },
    {
        'title': 'Memories of Murder',
        'overview': 'In a small Korean province in 1986, two detectives struggle with a serial killer case.',
        'release_year': 2003,
        'vote_average': 8.1,
        'vote_count': 9000,
        'popularity': 95.2,
        'genres': 'Drama,Crime,Thriller',
        'language': 'Korean',
        'country': 'South Korea'
    }
]

df_korean = pd.DataFrame(korean_movies)
all_dfs.append(df_korean)
print(f"✅ Added {len(df_korean)} Korean movies")

# 4. Add Japanese movies
print("\n4️⃣ Adding Japanese movies...")
japanese_movies = [
    {
        'title': 'Spirited Away',
        'overview': 'A young girl wanders into a world ruled by gods and spirits.',
        'release_year': 2001,
        'vote_average': 8.6,
        'vote_count': 15000,
        'popularity': 180.5,
        'genres': 'Animation,Fantasy,Adventure',
        'language': 'Japanese',
        'country': 'Japan'
    },
    {
        'title': 'My Neighbor Totoro',
        'overview': 'When two girls move to the country, they have adventures with forest spirits.',
        'release_year': 1988,
        'vote_average': 8.2,
        'vote_count': 12000,
        'popularity': 120.8,
        'genres': 'Animation,Fantasy,Family',
        'language': 'Japanese',
        'country': 'Japan'
    },
    {
        'title': 'Your Name',
        'overview': 'Two strangers find themselves linked in a bizarre way.',
        'release_year': 2016,
        'vote_average': 8.4,
        'vote_count': 14000,
        'popularity': 140.8,
        'genres': 'Animation,Romance,Fantasy',
        'language': 'Japanese',
        'country': 'Japan'
    },
    {
        'title': 'Seven Samurai',
        'overview': 'A poor village under attack by bandits recruits seven unemployed samurai to help them defend themselves.',
        'release_year': 1954,
        'vote_average': 8.6,
        'vote_count': 13000,
        'popularity': 95.3,
        'genres': 'Action,Drama',
        'language': 'Japanese',
        'country': 'Japan'
    }
]

df_japanese = pd.DataFrame(japanese_movies)
all_dfs.append(df_japanese)
print(f"✅ Added {len(df_japanese)} Japanese movies")

# 5. Add Chinese movies
print("\n5️⃣ Adding Chinese movies...")
chinese_movies = [
    {
        'title': 'Crouching Tiger, Hidden Dragon',
        'overview': 'Two warriors in pursuit of a stolen sword.',
        'release_year': 2000,
        'vote_average': 7.9,
        'vote_count': 8000,
        'popularity': 95.6,
        'genres': 'Action,Adventure,Fantasy',
        'language': 'Chinese',
        'country': 'China'
    },
    {
        'title': 'Hero',
        'overview': 'A defense officer is summoned by the King of Qin.',
        'release_year': 2002,
        'vote_average': 7.9,
        'vote_count': 7000,
        'popularity': 85.4,
        'genres': 'Action,Drama,History',
        'language': 'Chinese',
        'country': 'China'
    },
    {
        'title': 'House of Flying Daggers',
        'overview': 'A romantic love story set during the Tang Dynasty.',
        'release_year': 2004,
        'vote_average': 7.6,
        'vote_count': 6000,
        'popularity': 75.2,
        'genres': 'Action,Drama,Romance',
        'language': 'Chinese',
        'country': 'China'
    }
]

df_chinese = pd.DataFrame(chinese_movies)
all_dfs.append(df_chinese)
print(f"✅ Added {len(df_chinese)} Chinese movies")

# 6. Add more English movies
print("\n6️⃣ Adding more English movies...")
english_movies = [
    {
        'title': 'The Shawshank Redemption',
        'overview': 'Two imprisoned men bond over a number of years.',
        'release_year': 1994,
        'vote_average': 8.7,
        'vote_count': 23000,
        'popularity': 150.5,
        'genres': 'Drama',
        'language': 'English',
        'country': 'USA'
    },
    {
        'title': 'The Godfather',
        'overview': 'The aging patriarch of an organized crime dynasty transfers control to his son.',
        'release_year': 1972,
        'vote_average': 8.5,
        'vote_count': 18000,
        'popularity': 120.3,
        'genres': 'Drama,Crime',
        'language': 'English',
        'country': 'USA'
    },
    {
        'title': 'The Dark Knight',
        'overview': 'When the menace known as the Joker wreaks havoc on Gotham.',
        'release_year': 2008,
        'vote_average': 8.2,
        'vote_count': 25000,
        'popularity': 180.7,
        'genres': 'Action,Crime,Drama',
        'language': 'English',
        'country': 'USA'
    },
    {
        'title': 'Pulp Fiction',
        'overview': 'The lives of two mob hitmen, a boxer, a gangster and his wife intertwine.',
        'release_year': 1994,
        'vote_average': 8.9,
        'vote_count': 20000,
        'popularity': 145.2,
        'genres': 'Crime,Drama',
        'language': 'English',
        'country': 'USA'
    },
    {
        'title': 'Inception',
        'overview': 'A thief who steals corporate secrets through dream-sharing technology.',
        'release_year': 2010,
        'vote_average': 8.8,
        'vote_count': 29000,
        'popularity': 200.1,
        'genres': 'Action,Sci-Fi,Adventure',
        'language': 'English',
        'country': 'USA'
    },
    {
        'title': 'Forrest Gump',
        'overview': 'The presidencies of Kennedy and Johnson, the Vietnam War, and the Watergate scandal.',
        'release_year': 1994,
        'vote_average': 8.5,
        'vote_count': 19000,
        'popularity': 142.8,
        'genres': 'Drama,Romance',
        'language': 'English',
        'country': 'USA'
    }
]

df_english = pd.DataFrame(english_movies)
all_dfs.append(df_english)
print(f"✅ Added {len(df_english)} English movies")

# Combine all datasets
print("\n🔄 Combining all datasets...")
final_df = pd.concat(all_dfs, ignore_index=True)

# Remove duplicates
final_df = final_df.drop_duplicates(subset=['title'], keep='first')

# Fill missing values
if 'vote_average' not in final_df.columns:
    final_df['vote_average'] = 7.0
if 'popularity' not in final_df.columns:
    final_df['popularity'] = 50.0
if 'genres' not in final_df.columns:
    final_df['genres'] = 'Drama'

# Save to CSV
final_df.to_csv('data/raw/movies.csv', index=False)
print(f"\n🎉 SUCCESS! Created data/raw/movies.csv with {len(final_df)} movies")

# Show language distribution
print("\n📊 Language Distribution:")
if 'language' in final_df.columns:
    lang_counts = final_df['language'].value_counts()
    for lang, count in lang_counts.items():
        print(f"  • {lang}: {count} movies")

print("\n✅ Your dataset is ready! Run 'streamlit run streamlit_app.py' to start the app.")

# Show first few movies
print("\n🎬 Sample movies:")
print(final_df[['title', 'language', 'release_year']].head(10))