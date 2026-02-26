import pandas as pd
import os

print("="*60)
print("🎬 CLEAN BURMESE MOVIES - FINAL VERSION")
print("="*60)

# File path
file_path = 'data/raw/movies.csv'

# Check if file exists
if not os.path.exists(file_path):
    print(f"❌ Error: {file_path} not found!")
    exit()

# Read existing data
df = pd.read_csv(file_path)
print(f"\n📊 Total movies before cleaning: {len(df)}")

# ===== LIST OF REAL BURMESE MOVIES (ONLY THESE ARE VALID) =====
real_burmese_titles = [
    'The Only Mom (လိပ်ပြာစံအိမ်)',  # Real
    'The Way Home (191)',             # Real
    'Master (မာစတာ)',                 # Real
    'Shwe Kyar (ရွှေကြာ)',             # Real
    'Kyan Sit Min (ကျန်စစ်မင်း)',       # Real
    'Mudras Call',                     # Real
    'Cardinal (ကဒ်ဒီနယ်)',              # Real
    'Yoma',                            # Real
    'The Key',                         # Real
    'A New Hope',                      # Real
    'The Bride (သတို့သမီး)'             # Real
]

# ===== LIST OF ALL FAKE/INVALID BURMESE MOVIE TITLES =====
fake_burmese_patterns = [
    # Generic "The" titles
    'The River', 'The Sun', 'The Moon', 'The Mountain', 'The City', 'The Forest',
    'The Ghost Wife', 'The Photograph', 'The Diary', 'The Letter', 'The Promise',
    'The Journey', 'The Dream', 'The Memory', 'The Last Night', 'The Road',
    'The Lake', 'The Island', 'The Mirror',
    
    # Sequels that don't exist
    'The Only Mom 2', 'The Only Mom 3',
    'Ta Kyi', 'Ta Kyi 2',
    'The River 2', 'The Sun 2', 'The Moon 2',
    
    # Other fake titles
    'A Little Thing Called Love', 'First Love', 'The Secret', 'Bad Apple',
    'Invisible', 'My Miracle',
]

print("\n🔍 Checking Burmese movies...")

# Separate Burmese and non-Burmese movies
burmese_movies = df[df['language'] == 'Burmese']
other_movies = df[df['language'] != 'Burmese']

print(f"\n📊 Found {len(burmese_movies)} Burmese movies total")
print(f"📊 Found {len(other_movies)} movies from other languages")

# Identify which Burmese movies are real vs fake
real_burmese_found = burmese_movies[burmese_movies['title'].isin(real_burmese_titles)]
fake_burmese_found = burmese_movies[~burmese_movies['title'].isin(real_burmese_titles)]

print(f"\n✅ REAL Burmese movies found: {len(real_burmese_found)}")
if len(real_burmese_found) > 0:
    for i, (_, movie) in enumerate(real_burmese_found.iterrows()):
        print(f"   {i+1}. {movie['title']}")

print(f"\n❌ FAKE Burmese movies to remove: {len(fake_burmese_found)}")
if len(fake_burmese_found) > 0:
    for i, (_, movie) in enumerate(fake_burmese_found.iterrows()):
        print(f"   {i+1}. {movie['title']}")

# Check for any fake movies that might be mislabeled as other languages
fake_in_other_langs = df[df['title'].isin(fake_burmese_patterns) & (df['language'] != 'Burmese')]
if len(fake_in_other_langs) > 0:
    print(f"\n⚠️ Found fake titles in other languages:")
    for i, (_, movie) in enumerate(fake_in_other_langs.iterrows()):
        print(f"   {i+1}. {movie['title']} ({movie['language']})")

# Keep only:
# 1. All non-Burmese movies (English, Korean, Japanese, Chinese)
# 2. Only REAL Burmese movies from our list
cleaned_df = pd.concat([
    other_movies,  # Keep all non-Burmese movies
    real_burmese_found  # Keep only real Burmese movies
], ignore_index=True)

# Sort by language for better organization
cleaned_df = cleaned_df.sort_values(['language', 'title']).reset_index(drop=True)

# Save the cleaned dataframe
cleaned_df.to_csv(file_path, index=False)

print(f"\n{'='*60}")
print("📊 CLEANING RESULTS")
print(f"{'='*60}")
print(f"📈 Total movies before: {len(df)}")
print(f"📉 Total movies after: {len(cleaned_df)}")
print(f"📊 Removed: {len(df) - len(cleaned_df)} fake movies")

print("\n🌍 Language Distribution AFTER cleaning:")
lang_counts = cleaned_df['language'].value_counts()
for lang, count in lang_counts.items():
    print(f"  {lang}: {count} movies")

print("\n🎬 Burmese Movies AFTER cleaning (ONLY REAL ONES):")
burmese_after = cleaned_df[cleaned_df['language'] == 'Burmese']
if len(burmese_after) > 0:
    for i, (_, movie) in enumerate(burmese_after.iterrows()):
        print(f"  {i+1}. {movie['title']} ({movie['release_year']}) - ⭐ {movie['vote_average']}")
else:
    print("  No Burmese movies found")

# Show sample of other languages to verify they're untouched
print("\n🎬 Sample of English Movies (still intact):")
english_sample = cleaned_df[cleaned_df['language'] == 'English'].head(5)
for i, (_, movie) in enumerate(english_sample.iterrows()):
    print(f"  {i+1}. {movie['title']}")

print("\n🎬 Sample of Korean Movies (still intact):")
korean_sample = cleaned_df[cleaned_df['language'] == 'Korean'].head(5)
for i, (_, movie) in enumerate(korean_sample.iterrows()):
    print(f"  {i+1}. {movie['title']}")

# Check if any fake movies remain
remaining_fakes = cleaned_df[cleaned_df['title'].str.contains('|'.join(fake_burmese_patterns), na=False)]
if len(remaining_fakes) > 0:
    print(f"\n⚠️ WARNING: Found {len(remaining_fakes)} possibly fake movies remaining:")
    for i, (_, movie) in enumerate(remaining_fakes.iterrows()):
        print(f"   {i+1}. {movie['title']} ({movie['language']})")
else:
    print("\n✅ No fake movies remain in database!")

print(f"\n💾 File saved to: {file_path}")
print("\n✅ Database cleaned successfully!")
print("✅ Only REAL Burmese movies are kept!")
print("✅ All other language movies are untouched!")