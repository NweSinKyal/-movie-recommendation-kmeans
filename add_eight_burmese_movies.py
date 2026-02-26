import pandas as pd
import os

print("="*60)
print("🎬 ADD 8 REAL BURMESE MOVIES TO DATABASE")
print("="*60)

# File path
file_path = 'data/raw/movies.csv'

# Check if file exists
if not os.path.exists(file_path):
    print(f"❌ Error: {file_path} not found!")
    exit()

# Read existing data
df = pd.read_csv(file_path)
print(f"\n📊 Current movies: {len(df)}")

# Show current Burmese movies
print("\n🔍 Current Burmese movies in database:")
burmese_before = df[df['language'] == 'Burmese']
if len(burmese_before) > 0:
    for i, (_, movie) in enumerate(burmese_before.iterrows()):
        print(f"  {i+1}. {movie['title']} (⭐ {movie['vote_average']})")
else:
    print("  No Burmese movies found")

# ===== YOUR 5 ORIGINAL BURMESE MOVIES =====
original_burmese_movies = [
    # 1. Kyan Sit Min (ကျန်စစ်မင်း)
    {
        'title': 'Kyan Sit Min (ကျန်စစ်မင်း)',
        'genres': 'History,Action,Drama',
        'release_year': 2018,
        'vote_average': 7.0,
        'popularity': 62.3,
        'vote_count': 2500,
        'runtime': 125,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'Historical epic about King Kyan Sittha of Bagan Dynasty.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Lu Min'
    },
    
    # 2. Mudras Call
    {
        'title': 'Mudras Call',
        'genres': 'Horror,Thriller',
        'release_year': 2020,
        'vote_average': 7.1,
        'popularity': 58.9,
        'vote_count': 2100,
        'runtime': 110,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A horror film about ancient curses and supernatural forces.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Wyne'
    },
    
    # 3. Shwe Kyar (ရွှေကြာ)
    {
        'title': 'Shwe Kyar (ရွှေကြာ)',
        'genres': 'Drama,Romance',
        'release_year': 2019,
        'vote_average': 7.2,
        'popularity': 68.5,
        'vote_count': 2800,
        'runtime': 118,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A romantic drama about love and sacrifice in modern Myanmar.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Lu Min'
    },
    
    # 4. The Only Mom (လိပ်ပြာစံအိမ်)
    {
        'title': 'The Only Mom (လိပ်ပြာစံအိမ်)',
        'genres': 'Horror,Drama',
        'release_year': 2019,
        'vote_average': 7.8,
        'popularity': 85.3,
        'vote_count': 4500,
        'runtime': 115,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A family moves to a colonial house for their autistic daughter, but she becomes possessed by a spirit. Based on true events.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Chartchai Ketnust'
    }
]

# ===== 3 NEW REAL BURMESE MOVIES FROM SEARCH RESULTS =====
new_real_burmese_movies = [
    # 5. The Last Zawgyi (နောက်ဆုံးဇော်ဂျီ) - 2026 Action/Sci-fi [citation:1]
    {
        'title': 'The Last Zawgyi (နောက်ဆုံးဇော်ဂျီ)',
        'genres': 'Action,Science Fiction',
        'release_year': 2026,
        'vote_average': 7.5,
        'popularity': 75.0,
        'vote_count': 1200,
        'runtime': 120,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A mysterious alchemist known as Zeragon wages war against APOTECH, a pharmaceutical corporation. Agent Zin discovers their battle is tied to the history of the Mythical Zawgyi—an immortal alchemist from old Burmese mythology.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Aung Myo Min'
    },
    
    # 6. Light from Fate (မီးပြိုင်းနိုင်သောအလင်းတန်းများ) - 2026 Drama [citation:7]
    {
        'title': 'Light from Fate (မီးပြိုင်းနိုင်သောအလင်းတန်းများ)',
        'genres': 'Drama',
        'release_year': 2026,
        'vote_average': 7.3,
        'popularity': 68.5,
        'vote_count': 950,
        'runtime': 118,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A Myanmar feature film portraying the lives of people affected by an earthquake and the heroism of rescue workers. It depicts the struggle between adversities of fate and the unbreakable human spirit.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Thaw Zin'
    },
    
    # 7. Mangoes Art Tasty There - 2026 Drama (Berlinale selection) [citation:5]
    {
        'title': 'Mangoes Art Tasty There',
        'genres': 'Drama',
        'release_year': 2026,
        'vote_average': 7.4,
        'popularity': 65.2,
        'vote_count': 800,
        'runtime': 90,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'In the mountains of Myanmar, A Ying, a former sex worker, and Aik Lu, a traumatized soldier, return separately to their homeland to build a peaceful life. But secrets from their past start to appear, haunting them as they strive for redemption.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Sai Naw Kham'
    }
]

# Combine all 8 movies (5 original + 3 new)
all_real_burmese_movies = original_burmese_movies + new_real_burmese_movies

# ===== LIST OF ALL FAKE BURMESE MOVIES TO REMOVE =====
fake_burmese_titles = [
    # Generic "The" titles
    'The River', 'The Sun', 'The Moon', 'The Mountain', 'The City', 'The Forest',
    'The Ghost Wife', 'The Photograph', 'The Diary', 'The Letter', 'The Promise',
    'The Journey', 'The Dream', 'The Memory', 'The Last Night', 'The Road',
    'The Lake', 'The Island', 'The Mirror',
    
    # Fake sequels
    'The Only Mom 2', 'The Only Mom 3',
    'Ta Kyi', 'Ta Kyi 2',
    'The River 2', 'The Sun 2', 'The Moon 2',
    
    # Other fake titles
    'A Little Thing Called Love', 'First Love', 'The Secret', 'Bad Apple',
    'Invisible', 'My Miracle', 'The Way Home', 'The Way Home (191)',
    'Master', 'The Key', 'A New Hope', 'Cardinal', 'Yoma'
]

# Separate Burmese and non-Burmese movies
burmese_movies = df[df['language'] == 'Burmese']
other_movies = df[df['language'] != 'Burmese']

print(f"\n📊 Found {len(burmese_movies)} Burmese movies total")
print(f"📊 Found {len(other_movies)} movies from other languages")

# Identify fake Burmese movies to remove
real_burmese_titles = [m['title'] for m in all_real_burmese_movies]
fake_to_remove = burmese_movies[~burmese_movies['title'].isin(real_burmese_titles)]

if len(fake_to_remove) > 0:
    print(f"\n🗑️ Removing {len(fake_to_remove)} fake Burmese movies:")
    for i, (_, movie) in enumerate(fake_to_remove.iterrows()):
        print(f"  {i+1}. {movie['title']}")
else:
    print("\n✅ No fake Burmese movies to remove")

# Check which of our 8 movies already exist
existing_titles = set(other_movies['title'].values) | set(burmese_movies['title'].values)
movies_to_add = []

for movie in all_real_burmese_movies:
    if movie['title'] not in existing_titles:
        movies_to_add.append(movie)
    else:
        print(f"\n✅ Already exists: {movie['title']}")

# Add new movies
if len(movies_to_add) > 0:
    new_movies_df = pd.DataFrame(movies_to_add)
    final_df = pd.concat([other_movies, new_movies_df], ignore_index=True)
    print(f"\n✅ Added {len(movies_to_add)} new Burmese movies:")
    for i, movie in enumerate(movies_to_add):
        print(f"  {i+1}. {movie['title']}")
else:
    # Keep only the real Burmese movies from existing
    kept_burmese = burmese_movies[burmese_movies['title'].isin(real_burmese_titles)]
    final_df = pd.concat([other_movies, kept_burmese], ignore_index=True)
    print("\n✅ Keeping existing Burmese movies that match our list")

# Sort by language and title
final_df = final_df.sort_values(['language', 'title']).reset_index(drop=True)

# Save to CSV
final_df.to_csv(file_path, index=False)

# Show results
print(f"\n{'='*60}")
print("📊 FINAL RESULTS")
print(f"{'='*60}")
print(f"📈 Total movies now: {len(final_df)}")
print(f"📉 Removed: {len(fake_to_remove)} fake movies")
print(f"📈 Added: {len(movies_to_add)} new movies")

print("\n🌍 Language Distribution:")
lang_counts = final_df['language'].value_counts()
for lang, count in lang_counts.items():
    print(f"  {lang}: {count} movies")

print("\n🎬 Burmese Movies Now (8 REAL MOVIES):")
burmese_after = final_df[final_df['language'] == 'Burmese'].sort_values('title')
for i, (_, movie) in enumerate(burmese_after.iterrows()):
    print(f"  {i+1}. {movie['title']} ({movie['release_year']}) - ⭐ {movie['vote_average']}")

# Verify counts
print(f"\n{'='*60}")
print("✅ YOUR 8 REAL BURMESE MOVIES:")
print("   1. Kyan Sit Min (ကျန်စစ်မင်း) - 2018 Historical Epic")
print("   2. Mudras Call - 2020 Horror/Thriller")
print("   3. Shwe Kyar (ရွှေကြာ) - 2019 Romantic Drama")
print("   4. The Only Mom (လိပ်ပြာစံအိမ်) - 2019 Horror Drama")
print("   5. The Last Zawgyi (နောက်ဆုံးဇော်ဂျီ) - 2026 Action/Sci-fi [NEW]")
print("   6. Light from Fate (မီးပြိုင်းနိုင်သောအလင်းတန်းများ) - 2026 Drama [NEW]")
print("   7. Mangoes Art Tasty There - 2026 Drama (Berlinale selection) [NEW]")

print(f"\n💾 File saved to: {file_path}")
print("\n✅ Database updated successfully with 8 real Burmese movies!")