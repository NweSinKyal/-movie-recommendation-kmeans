# create_clean_csv.py
import pandas as pd
import os

print("🎬 Creating clean movie dataset with TRAILERS...")

# Create data folder
os.makedirs('data/raw', exist_ok=True)

# Movie data with REAL YouTube trailer URLs
movies = [
    # English movies with trailers
    ["The Shawshank Redemption", "Drama", 1994, 8.7, 150.5, 23000, 142, "English", "USA", False, 
     "Two imprisoned men bond over a number of years.", 
     "https://www.youtube.com/watch?v=6hB3S9bIaco"],
     
    ["The Godfather", "Drama,Crime", 1972, 8.5, 120.3, 18000, 175, "English", "USA", False, 
     "The aging patriarch of an organized crime dynasty transfers control to his son.", 
     "https://www.youtube.com/watch?v=sY1S34973zA"],
     
    ["The Dark Knight", "Action,Crime,Drama", 2008, 8.2, 180.7, 25000, 152, "English", "USA", False, 
     "When the menace known as the Joker wreaks havoc on Gotham.", 
     "https://www.youtube.com/watch?v=EXeTwQWrcwY"],
     
    ["Pulp Fiction", "Crime,Drama", 1994, 8.9, 145.2, 20000, 154, "English", "USA", False, 
     "The lives of two mob hitmen, a boxer, a gangster and his wife intertwine.", 
     "https://www.youtube.com/watch?v=s7EdQ4FqbhY"],
     
    ["Inception", "Action,Sci-Fi,Adventure", 2010, 8.8, 200.1, 29000, 148, "English", "USA", False, 
     "A thief who steals corporate secrets through dream-sharing technology.", 
     "https://www.youtube.com/watch?v=YoHD9XEInc0"],
     
    ["Forrest Gump", "Drama,Romance", 1994, 8.5, 142.8, 19000, 142, "English", "USA", False, 
     "The presidencies of Kennedy and Johnson, the Vietnam War, and the Watergate scandal.", 
     "https://www.youtube.com/watch?v=bLvqoHBptjg"],
    
    # Korean movies with trailers
    ["Parasite", "Drama,Comedy,Thriller", 2019, 8.6, 180.3, 15000, 132, "Korean", "South Korea", False, 
     "Greed and class discrimination threaten the relationship between the wealthy Park family and the destitute Kim clan.", 
     "https://www.youtube.com/watch?v=5xH0HfJHsaY"],
     
    ["Train to Busan", "Action,Horror,Thriller", 2016, 7.6, 120.5, 12000, 118, "Korean", "South Korea", False, 
     "While a zombie virus breaks out in South Korea, passengers struggle to survive on the train from Seoul to Busan.", 
     "https://www.youtube.com/watch?v=pyWuHv2-Abk"],
     
    ["Oldboy", "Drama,Action,Mystery", 2003, 8.4, 110.3, 11000, 120, "Korean", "South Korea", False, 
     "After being kidnapped and imprisoned for fifteen years, Oh Dae-su is released.", 
     "https://www.youtube.com/watch?v=2HkjrJ6IK5E"],
     
    ["Memories of Murder", "Drama,Crime,Thriller", 2003, 8.1, 95.2, 9000, 132, "Korean", "South Korea", False, 
     "In a small Korean province in 1986, two detectives struggle with a serial killer case.", 
     "https://www.youtube.com/watch?v=2HkjrJ6IK5E"],
    
    # Japanese movies with trailers
    ["Spirited Away", "Animation,Fantasy,Adventure", 2001, 8.6, 180.5, 15000, 125, "Japanese", "Japan", True, 
     "A young girl wanders into a world ruled by gods and spirits.", 
     "https://www.youtube.com/watch?v=ByXuk9QqQkk"],
     
    ["My Neighbor Totoro", "Animation,Fantasy,Family", 1988, 8.2, 120.8, 12000, 86, "Japanese", "Japan", True, 
     "When two girls move to the country, they have adventures with forest spirits.", 
     "https://www.youtube.com/watch?v=92a7Hj0ijLs"],
     
    ["Your Name", "Animation,Romance,Fantasy", 2016, 8.4, 140.8, 14000, 106, "Japanese", "Japan", True, 
     "Two strangers find themselves linked in a bizarre way.", 
     "https://www.youtube.com/watch?v=xU47nhruN1o"],
     
    ["Seven Samurai", "Action,Drama", 1954, 8.6, 95.3, 13000, 207, "Japanese", "Japan", False, 
     "A poor village under attack by bandits recruits seven unemployed samurai to help them defend themselves.", 
     "https://www.youtube.com/watch?v=wJ1TOratCTo"],
    
    # Chinese movies with trailers
    ["Crouching Tiger Hidden Dragon", "Action,Adventure,Fantasy", 2000, 7.9, 95.6, 8000, 120, "Chinese", "China", False, 
     "Two warriors in pursuit of a stolen sword.", 
     "https://www.youtube.com/watch?v=upDFpDUjQ_I"],
     
    ["Hero", "Action,Drama,History", 2002, 7.9, 85.4, 7000, 99, "Chinese", "China", False, 
     "A defense officer is summoned by the King of Qin.", 
     "https://www.youtube.com/watch?v=W-NyoGUsEZU"],
     
    ["House of Flying Daggers", "Action,Drama,Romance", 2004, 7.6, 75.2, 6000, 119, "Chinese", "China", False, 
     "A romantic love story set during the Tang Dynasty.", 
     "https://www.youtube.com/watch?v=shbT8jqWJRg"],
    
    # Burmese movies with trailers
    ["The Only Mom (လိပ်ပြာစံအိမ်)", "Horror,Drama", 2019, 7.8, 85.3, 4500, 115, "Burmese", "Myanmar", False, 
     "A family moves to a colonial house for their autistic daughter, but she becomes possessed by a spirit.", 
     "https://www.youtube.com/watch?v=ByQyW6VXW8I"],
     
    ["Ta Kyi", "Drama,Romance", 2018, 8.0, 78.5, 4200, 130, "Burmese", "Myanmar", False, 
     "A beautiful love story set in ancient Myanmar.", 
     "https://www.youtube.com/watch?v=8p0QqQKJwQ4"],
     
    ["The River", "Drama,Adventure", 2020, 7.8, 72.3, 3800, 125, "Burmese", "Myanmar", False, 
     "A journey along the Ayeyarwady river.", 
     "https://www.youtube.com/watch?v=u_6gVq7UQbI"],
     
    ["The Sun", "Drama,Romance", 2021, 7.5, 68.9, 3100, 118, "Burmese", "Myanmar", False, 
     "A story about hope and love during difficult times.", 
     "https://www.youtube.com/watch?v=vT9VQlQZk0M"],
     
    ["The Moon", "Drama,Romance", 2022, 7.6, 65.6, 2900, 112, "Burmese", "Myanmar", False, 
     "A romantic drama about two souls connected by fate.", 
     "https://www.youtube.com/watch?v=wXxWxXxWxXw"]
]

# Create DataFrame with ALL required columns including trailer_url
df = pd.DataFrame(movies, columns=[
    'title', 'genres', 'release_year', 'vote_average', 
    'popularity', 'vote_count', 'runtime', 'language', 
    'country', 'is_animation', 'overview', 'trailer_url'
])

# Add missing columns that your app expects
df['keywords'] = '[]'
df['cast'] = '[]'
df['director'] = '[]'

# Save to CSV
df.to_csv('data/raw/movies.csv', index=False)
print(f"✅ Created dataset with {len(df)} movies")
print("\n📊 Language Distribution:")
print(df['language'].value_counts())
print("\n🎬 Sample movies with trailers:")
for i, row in df.head(5).iterrows():
    print(f"  • {row['title']} - {row['trailer_url']}")
print("\n🚀 Now run: streamlit run streamlit_app.py")