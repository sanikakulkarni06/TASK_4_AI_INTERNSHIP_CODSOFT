#!/usr/bin/env python
# coding: utf-8

# In[5]:


# Simple Movie Recommendation System
# Step 1: Movie data (movie name : genre)
movies = {
    "Avengers": "Action Sci-Fi",
    "Iron Man": "Action Sci-Fi",
    "Thor": "Action Fantasy",
    "Titanic": "Romance Drama",
    "Notebook": "Romance Drama",
    "Inception": "Sci-Fi Thriller",
    "Interstellar": "Sci-Fi Drama",
    "Jumanji": "Action Fantasy"
}
# Step 2: Function to recommend movies
def recommend_movie(user_movie):
    if user_movie not in movies:
        print("Movie not found in database")
        return
    
    user_genre = movies[user_movie]
    print("\nRecommended movies for you:")

    for movie, genre in movies.items():
        if movie != user_movie and genre == user_genre:
            print("-", movie)

# Step 3: User input
user_choice = input("Enter a movie you like: ")

recommend_movie(user_choice)


# In[ ]:




