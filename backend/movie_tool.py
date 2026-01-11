import os
import httpx
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

OMDB_API_KEY = os.getenv("OMDB_API_KEY")

@tool
def get_movie_info(movie_name: str) -> str:
    """
    Fetches movie information from OMDB API.
    Returns IMDB rating, director, and a short plot summary.
    If the movie is not found, returns an error message.
    """
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={OMDB_API_KEY}"
    
    response = httpx.get(url)
    data = response.json()
    
    if data.get("Response") == "False":
        return f"Not found: '{movie_name}' doesn't appear to be a valid movie title. Please check the spelling or try another title."
    
    title = data.get("Title", "N/A")
    year = data.get("Year", "N/A")
    director = data.get("Director", "N/A")
    imdb_rating = data.get("imdbRating", "N/A")
    plot = data.get("Plot", "N/A")
    
    return f"""
Movie: {title} ({year})
Director: {director}
IMDB Rating: {imdb_rating}/10
Plot: {plot}
"""