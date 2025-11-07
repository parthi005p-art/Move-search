from dotenv import load_dotenv
load_dotenv()

import os
import requests
from django.shortcuts import render
from django.conf import settings

# 🔹 Load the OMDB API key from .env (if not found, fallback text used)
OMDB_API_KEY = os.environ.get('OMDB_API_KEY', '87574af5')

def movie_search(request):
    query = request.GET.get('q', '').strip()
    movie = None
    error = None

    if query:
        api_url = "http://www.omdbapi.com/?i=tt3896198"
        params = {
            'apikey': OMDB_API_KEY,
            't': query,
            'plot': 'short',
        }
        try:
            resp = requests.get(api_url, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()

            if data.get('Response') == "True":
                movie = {
                    'title': data.get('Title', 'N/A'),
                    'year': data.get('Year', 'N/A'),
                    'genre': data.get('Genre', 'N/A'),
                    'imdb_rating': data.get('imdbRating', 'N/A'),
                    'poster': data.get('Poster') if data.get('Poster') and data.get('Poster') != 'N/A' else None,
                    'plot': data.get('Plot', ''),
                    'director': data.get('Director', ''),
                }
            else:
                error = data.get('Error', 'Movie not found.')
        except requests.RequestException:
            error = "Network error. Please try again."

    context = {
        'query': query,
        'movie': movie,
        'error': error,
    }
    return render(request, 'searchapp/search.html', context)
