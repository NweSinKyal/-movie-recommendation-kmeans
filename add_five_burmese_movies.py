import pandas as pd
import os

print("="*60)
print("🎬 ADD 5 SPECIFIC BURMESE MOVIES TO DATABASE")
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

# ===== ONLY THESE 5 BURMESE MOVIES TO KEEP/ADD =====
specific_burmese_movies = [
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
    
    # 4. The Bride (သတို့သမီး)
    {
        'title': 'The Bride (သတို့သမီး)',
        'genres': 'Horror,Drama',
        'release_year': 2023,
        'vote_average': 7.1,
        'popularity': 60.2,
        'vote_count': 2100,
        'runtime': 118,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A horror film about a bride who discovers dark secrets on her wedding day.',
        'keywords': '[]',
        'cast': '[]',
        'director': 'Hein Soe'
    },
    
    # 5. The Only Mom (လိပ်ပြာစံအိမ်)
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
    'Invisible', 'My Miracle', 'Master', 'The Key', 'A New Hope',
    'Cardinal', 'Yoma', 'The Way Home', 'The Way Home (191)'
]

# Separate Burmese and non-Burmese movies
burmese_movies = df[df['language'] == 'Burmese']
other_movies = df[df['language'] != 'Burmese']

print(f"\n📊 Found {len(burmese_movies)} Burmese movies total")
print(f"📊 Found {len(other_movies)} movies from other languages")

# Identify fake Burmese movies to remove
fake_to_remove = burmese_movies[~burmese_movies['title'].isin([m['title'] for m in specific_burmese_movies])]

if len(fake_to_remove) > 0:
    print(f"\n🗑️ Removing {len(fake_to_remove)} fake Burmese movies:")
    for i, (_, movie) in enumerate(fake_to_remove.iterrows()):
        print(f"  {i+1}. {movie['title']}")
else:
    print("\n✅ No fake Burmese movies to remove")

# Check which of our 5 movies already exist
existing_titles = set(other_movies['title'].values) | set([m['title'] for m in specific_burmese_movies if m['title'] in burmese_movies['title'].values])
movies_to_add = []

for movie in specific_burmese_movies:
    if movie['title'] not in existing_titles and movie['title'] not in [m['title'] for m in movies_to_add]:
        movies_to_add.append(movie)
    elif movie['title'] in burmese_movies['title'].values:
        print(f"\n✅ Already exists: {movie['title']}")

# Add new movies
if len(movies_to_add) > 0:
    new_movies_df = pd.DataFrame(movies_to_add)
    final_df = pd.concat([other_movies, new_movies_df], ignore_index=True)
    print(f"\n✅ Added {len(movies_to_add)} new Burmese movies:")
    for i, movie in enumerate(movies_to_add):
        print(f"  {i+1}. {movie['title']}")
else:
    # Keep only the 5 specified Burmese movies from existing
    kept_burmese = burmese_movies[burmese_movies['title'].isin([m['title'] for m in specific_burmese_movies])]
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

print("\n🎬 Burmese Movies Now (ONLY THESE 5):")
burmese_after = final_df[final_df['language'] == 'Burmese'].sort_values('title')
for i, (_, movie) in enumerate(burmese_after.iterrows()):
    print(f"  {i+1}. {movie['title']} ({movie['release_year']}) - ⭐ {movie['vote_average']}")

# Verify counts
if len(burmese_after) == 5:
    print("\n✅ SUCCESS! Exactly 5 Burmese movies in database:")
    print("   1. Kyan Sit Min (ကျန်စစ်မင်း)")
    print("   2. Mudras Call")
    print("   3. Shwe Kyar (ရွှေကြာ)")
    print("   4. The Bride (သတို့သမီး)")
    print("   5. The Only Mom (လိပ်ပြာစံအိမ်)")
else:
    print(f"\n⚠️ Warning: Found {len(burmese_after)} Burmese movies (expected 5)")

print(f"\n💾 File saved to: {file_path}")
print("\n✅ Database updated successfully!")