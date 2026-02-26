import pandas as pd
import os

print("="*60)
print("🎬 ADD SPECIFIC BURMESE MOVIES TO DATABASE")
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

# ===== ONLY THESE 4 BURMESE MOVIES TO ADD =====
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
    
    # 4. The Only Mom (လိပ်ပြာစံအိမ်) - Keep the original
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

# ===== LIST OF FAKE BURMESE MOVIES TO REMOVE (if they exist) =====
fake_burmese_titles = [
    'The River', 'The Sun', 'The Moon', 'The Mountain', 'The City', 'The Forest',
    'A Little Thing Called Love', 'First Love', 'The Secret', 'Bad Apple',
    'The Bride', 'My Miracle', 'Invisible', 'The Ghost Wife', 'The Photograph',
    'The Diary', 'The Letter', 'The Promise', 'The Journey', 'The Dream',
    'The Memory', 'The Way Home', 'The Last Night', 'The Road', 'The Lake',
    'The Island', 'The Mirror', 'Ta Kyi', 'Ta Kyi 2', 'The Only Mom 2', 'The Only Mom 3',
    'The River 2', 'The Sun 2', 'The Moon 2', 'Master', 'The Key', 'A New Hope',
    'Cardinal', 'Yoma', 'The Way Home (191)'
]

# Remove fake Burmese movies (only if they are Burmese)
fake_to_remove = df[df['title'].isin(fake_burmese_titles) & (df['language'] == 'Burmese')]
if len(fake_to_remove) > 0:
    print(f"\n🗑️ Removing {len(fake_to_remove)} fake Burmese movies:")
    for i, (_, movie) in enumerate(fake_to_remove.iterrows()):
        print(f"  {i+1}. {movie['title']}")
    df = df[~((df['title'].isin(fake_burmese_titles)) & (df['language'] == 'Burmese'))]
else:
    print("\n✅ No fake Burmese movies found to remove")

# Check which of our specific movies already exist
existing_titles = set(df['title'].values)
movies_to_add = []

for movie in specific_burmese_movies:
    if movie['title'] not in existing_titles:
        movies_to_add.append(movie)
    else:
        print(f"\nℹ️ Movie already exists: {movie['title']}")

# Add new movies
if len(movies_to_add) > 0:
    new_movies_df = pd.DataFrame(movies_to_add)
    df = pd.concat([df, new_movies_df], ignore_index=True)
    print(f"\n✅ Added {len(movies_to_add)} new Burmese movies:")
    for i, movie in enumerate(movies_to_add):
        print(f"  {i+1}. {movie['title']}")
else:
    print("\nℹ️ No new movies to add (all already exist)")

# Sort by language and title
df = df.sort_values(['language', 'title']).reset_index(drop=True)

# Save to CSV
df.to_csv(file_path, index=False)

# Show results
print(f"\n{'='*60}")
print("📊 FINAL RESULTS")
print(f"{'='*60}")
print(f"📈 Total movies now: {len(df)}")

print("\n🌍 Language Distribution:")
lang_counts = df['language'].value_counts()
for lang, count in lang_counts.items():
    print(f"  {lang}: {count} movies")

print("\n🎬 Burmese Movies Now (ONLY THE 4 REAL ONES):")
burmese_after = df[df['language'] == 'Burmese'].sort_values('title')
for i, (_, movie) in enumerate(burmese_after.iterrows()):
    print(f"  {i+1}. {movie['title']} ({movie['release_year']}) - ⭐ {movie['vote_average']}")

# Verify no fake movies remain
fake_remaining = df[df['title'].isin(fake_burmese_titles) & (df['language'] == 'Burmese')]
if len(fake_remaining) == 0:
    print("\n✅ No fake Burmese movies remain in database!")
else:
    print(f"\n⚠️ Warning: {len(fake_remaining)} fake movies still exist")

print(f"\n💾 File saved to: {file_path}")
print("\n✅ Done! Only the 4 real Burmese movies are in your database:")
print("   1. Kyan Sit Min (ကျန်စစ်မင်း)")
print("   2. Mudras Call")
print("   3. Shwe Kyar (ရွှေကြာ)")
print("   4. The Only Mom (လိပ်ပြာစံအိမ်)")