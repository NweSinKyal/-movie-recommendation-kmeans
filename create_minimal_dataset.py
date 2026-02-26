# create_minimal_dataset.py
import pandas as pd

print("🎬 Creating minimal movie dataset...")

movies = [
    # English movies
    ["The Shawshank Redemption", "Drama", 1994, 8.7, 150.5, "English", "USA"],
    ["The Godfather", "Drama,Crime", 1972, 8.5, 120.3, "English", "USA"],
    ["The Dark Knight", "Action,Crime", 2008, 8.2, 180.7, "English", "USA"],
    ["Pulp Fiction", "Crime,Drama", 1994, 8.9, 145.2, "English", "USA"],
    ["Inception", "Action,Sci-Fi", 2010, 8.8, 200.1, "English", "USA"],
    
    # Korean movies
    ["Parasite", "Drama,Comedy", 2019, 8.6, 180.3, "Korean", "South Korea"],
    ["Train to Busan", "Action,Horror", 2016, 7.6, 120.5, "Korean", "South Korea"],
    ["Oldboy", "Drama,Action", 2003, 8.4, 110.3, "Korean", "South Korea"],
    
    # Japanese movies
    ["Spirited Away", "Animation,Fantasy", 2001, 8.6, 180.5, "Japanese", "Japan"],
    ["My Neighbor Totoro", "Animation,Fantasy", 1988, 8.2, 120.8, "Japanese", "Japan"],
    ["Your Name", "Animation,Romance", 2016, 8.4, 140.8, "Japanese", "Japan"],
    
    # Chinese movies
    ["Crouching Tiger Hidden Dragon", "Action,Adventure", 2000, 7.9, 95.6, "Chinese", "China"],
    ["Hero", "Action,Drama", 2002, 7.9, 85.4, "Chinese", "China"],
    
    # Burmese movies
    ["The Only Mom", "Horror,Drama", 2019, 7.8, 85.3, "Burmese", "Myanmar"],
    ["Ta Kyi", "Drama,Romance", 2018, 8.0, 78.5, "Burmese", "Myanmar"],
    ["The River", "Drama,Adventure", 2020, 7.8, 72.3, "Burmese", "Myanmar"]
]

df = pd.DataFrame(movies, columns=['title', 'genres', 'release_year', 'vote_average', 'popularity', 'language', 'country'])

# Save to CSV
import os
os.makedirs('data/raw', exist_ok=True)
df.to_csv('data/raw/movies.csv', index=False)

print(f"✅ Created dataset with {len(df)} movies")
print("\n📊 Language Distribution:")
print(df['language'].value_counts())
print("\n🚀 Run: streamlit run streamlit_app.py")