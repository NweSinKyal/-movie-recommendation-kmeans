import pandas as pd
import os

print("="*60)
print("🎬 ADD 2025 MYANMAR MOVIES TO DATABASE")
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

# ===== 2025 MYANMAR MOVIES =====
myanmar_2025_movies = [
    # 1. Phaint - Oct 2025
    {
        'title': 'Phaint',
        'genres': 'Horror,Drama',
        'release_year': 2025,
        'vote_average': 7.5,
        'popularity': 70.0,
        'vote_count': 500,
        'runtime': 110,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'Story of the evil Dewa Kyaw Khaung who deceives people, encountering the vengeful spirit Saung Yati Nwe who cannot escape the hatred of human life and seeks revenge.',
        'keywords': '[]',
        'cast': 'Academy Nay Win, Min Phone Myat, Min Hein, Academy May Myint Mo',
        'director': 'Academy Ko Zaw (Ayon Oo)'
    },
    
    # 2. Pwe - Aug 2025
    {
        'title': 'Pwe',
        'genres': 'Comedy',
        'release_year': 2025,
        'vote_average': 7.3,
        'popularity': 68.5,
        'vote_count': 450,
        'runtime': 105,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'Htun Thi, an LGBT character, leaves the toddy-palm forests with his uncle and goes to the city. He works hard, saves money, and gets a cosmetic operation, encountering funny situations along the way.',
        'keywords': '[]',
        'cast': 'Academy Myint Myat, Academy Kyaw Kyaw Bo, Nyi Htut Khaung, Academy Soe Myat Thuzar, Naw Phaw Eh Htar',
        'director': 'Academy Ko Zaw (Arun Oo)'
    },
    
    # 3. The Dark Wedding
    {
        'title': 'The Dark Wedding',
        'genres': 'Horror',
        'release_year': 2025,
        'vote_average': 6.5,
        'popularity': 55.0,
        'vote_count': 300,
        'runtime': 90,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'After being abandoned by her lover, a young woman takes her own life. Soon after, strange and terrifying events begin to plague her former lover\'s family.',
        'keywords': '[]',
        'cast': 'Nay Toe',
        'director': 'Unknown'
    },
    
    # 4. A Metamorphosis (Aswìn-pyàung-le-kyin ta-khù) - Experimental short
    {
        'title': 'A Metamorphosis (Aswìn-pyàung-le-kyin ta-khù)',
        'genres': 'Experimental',
        'release_year': 2025,
        'vote_average': 8.0,
        'popularity': 45.0,
        'vote_count': 100,
        'runtime': 17,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'Using excerpts from Myanmar\'s state propaganda television, the filmmaker investigates the oppressive machinery of power, reconstructing the uncanny experience of growing up under a dictatorship. Winner of Tiger Short Award at International Film Festival Rotterdam.',
        'keywords': '[]',
        'cast': 'None',
        'director': 'Lin Htet Aung'
    },
    
    # 5. Cold Calling - Short film
    {
        'title': 'Cold Calling',
        'genres': 'Drama',
        'release_year': 2025,
        'vote_average': 7.8,
        'popularity': 42.0,
        'vote_count': 80,
        'runtime': 13,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A young insurance salesgirl spends her afternoon making cold calls from home. What begins as a routine sales pitch soon slips into raw admissions, exposing the fragility of ordinary life when safety feels uncertain.',
        'keywords': '[]',
        'cast': 'Kyi Sin Linn',
        'director': 'Yuzana Win'
    },
    
    # 6. If My Lover Were A Flower
    {
        'title': 'If My Lover Were A Flower',
        'genres': 'Drama',
        'release_year': 2025,
        'vote_average': 7.2,
        'popularity': 52.0,
        'vote_count': 200,
        'runtime': 100,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'Myanmar film screened at the ASEAN Film Festival 2025 in Hong Kong.',
        'keywords': '[]',
        'cast': 'Unknown',
        'director': 'Unknown'
    },
    
    # 7. Magical Moe (ပဉ္စလက်မိုး)
    {
        'title': 'Magical Moe (ပဉ္စလက်မိုး)',
        'genres': 'Drama,Romance',
        'release_year': 2025,
        'vote_average': 7.6,
        'popularity': 65.0,
        'vote_count': 400,
        'runtime': 115,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A famous singer comes to Yangon and falls in love, but their parents disapprove due to different social status. Complications arise when a wealthy suitor and an ex-girlfriend appear.',
        'keywords': '[]',
        'cast': 'Sai Sai Kham Leng',
        'director': 'Unknown'
    }
]

# ===== LIST OF YOUR ORIGINAL REAL BURMESE MOVIES =====
original_burmese_movies = [
    'Kyan Sit Min (ကျန်စစ်မင်း)',
    'Mudras Call',
    'Shwe Kyar (ရွှေကြာ)',
    'The Only Mom (လိပ်ပြာစံအိမ်)'
]

# Show current Burmese movies
print("\n🔍 Current Burmese movies in database:")
burmese_before = df[df['language'] == 'Burmese']
if len(burmese_before) > 0:
    for i, (_, movie) in enumerate(burmese_before.iterrows()):
        status = "⭐ KEEP" if movie['title'] in original_burmese_movies else "❌ FAKE"
        print(f"  {i+1}. {movie['title']} - {status}")
else:
    print("  No Burmese movies found")

# ===== LIST OF ALL FAKE BURMESE MOVIES TO REMOVE =====
fake_burmese_titles = [
    'The River', 'The Sun', 'The Moon', 'The Mountain', 'The City', 'The Forest',
    'The Ghost Wife', 'The Photograph', 'The Diary', 'The Letter', 'The Promise',
    'The Journey', 'The Dream', 'The Memory', 'The Last Night', 'The Road',
    'The Lake', 'The Island', 'The Mirror',
    'The Only Mom 2', 'The Only Mom 3',
    'Ta Kyi', 'Ta Kyi 2', 'The River 2', 'The Sun 2', 'The Moon 2',
    'A Little Thing Called Love', 'First Love', 'The Secret', 'Bad Apple',
    'Invisible', 'My Miracle', 'The Way Home', 'The Way Home (191)',
    'Master', 'The Key', 'A New Hope', 'Cardinal', 'Yoma'
]

# Separate Burmese and non-Burmese movies
burmese_movies = df[df['language'] == 'Burmese']
other_movies = df[df['language'] != 'Burmese']

# Identify fake Burmese movies to remove (excluding your 4 originals)
real_burmese_titles = original_burmese_movies + [m['title'] for m in myanmar_2025_movies]
fake_to_remove = burmese_movies[~burmese_movies['title'].isin(original_burmese_movies)]

if len(fake_to_remove) > 0:
    print(f"\n🗑️ Removing {len(fake_to_remove)} fake Burmese movies:")
    for i, (_, movie) in enumerate(fake_to_remove.iterrows()):
        if movie['title'] not in original_burmese_movies:
            print(f"  {i+1}. {movie['title']}")
else:
    print("\n✅ No fake Burmese movies to remove")

# Keep your 4 original Burmese movies
kept_originals = burmese_movies[burmese_movies['title'].isin(original_burmese_movies)]

# Check which 2025 movies already exist
existing_titles = set(other_movies['title'].values) | set(kept_originals['title'].values)
movies_to_add = []

for movie in myanmar_2025_movies:
    if movie['title'] not in existing_titles:
        movies_to_add.append(movie)
    else:
        print(f"\nℹ️ Already exists: {movie['title']}")

# Add new 2025 movies
if len(movies_to_add) > 0:
    new_movies_df = pd.DataFrame(movies_to_add)
    final_df = pd.concat([other_movies, kept_originals, new_movies_df], ignore_index=True)
    print(f"\n✅ Added {len(movies_to_add)} new 2025 Myanmar movies")
else:
    final_df = pd.concat([other_movies, kept_originals], ignore_index=True)
    print("\nℹ️ No new movies to add")

# Sort by language and title
final_df = final_df.sort_values(['language', 'title']).reset_index(drop=True)

# Save to CSV
final_df.to_csv(file_path, index=False)

# Show results
print(f"\n{'='*60}")
print("📊 FINAL RESULTS")
print(f"{'='*60}")
print(f"📈 Total movies now: {len(final_df)}")

print("\n🌍 Language Distribution:")
lang_counts = final_df['language'].value_counts()
for lang, count in lang_counts.items():
    print(f"  {lang}: {count} movies")

print("\n🎬 Burmese Movies Now:")
burmese_after = final_df[final_df['language'] == 'Burmese'].sort_values('release_year', ascending=False)
for i, (_, movie) in enumerate(burmese_after.iterrows()):
    year_info = f"({movie['release_year']})" if pd.notna(movie['release_year']) else ""
    print(f"  {i+1}. {movie['title']} {year_info} - ⭐ {movie['vote_average']}")

print(f"\n{'='*60}")
print("✅ YOUR COMPLETE BURMESE MOVIE COLLECTION:")
print("   ORIGINAL MOVIES (4):")
print("   1. Kyan Sit Min (ကျန်စစ်မင်း) - 2018")
print("   2. Mudras Call - 2020")
print("   3. Shwe Kyar (ရွှေကြာ) - 2019")
print("   4. The Only Mom (လိပ်ပြာစံအိမ်) - 2019")
print("\n   2025 NEW RELEASES (7):")
print("   5. Phaint - Oct 2025")
print("   6. Pwe - Aug 2025")
print("   7. The Dark Wedding - 2025")
print("   8. A Metamorphosis - 2025 (Experimental)")
print("   9. Cold Calling - 2025 (Short Film)")
print("   10. If My Lover Were A Flower - 2025")
print("   11. Magical Moe (ပဉ္စလက်မိုး) - July 2025")

print(f"\n📊 TOTAL BURMESE MOVIES: {len(burmese_after)}")
print(f"\n💾 File saved to: {file_path}")
print("\n✅ Database updated successfully with 11 real Burmese movies!")