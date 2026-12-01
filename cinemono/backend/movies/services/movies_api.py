import requests
from rest_framework.response import Response

from .client import apiClient
from .helper import tmdb_error_handler
from .movie_services import transform_movies_list

def movie_search(query):
    try:
        movies = apiClient("search/movie", params={"query": query, "sort_by": "popularity.desc"})
        return Response(transform_movies_list(movies))
    except requests.exceptions.RequestException as ex:
        return tmdb_error_handler(ex)

def now_playing_movies(page=1):
    try:
        movies = apiClient("movie/now_playing", params={"page": page})

        return Response(transform_movies_list(movies))
    except requests.exceptions.RequestException as ex:
        return tmdb_error_handler(ex)
    
def trending_movies(page=1):
    try:
        movies = apiClient("trending/movie/week", params={"page": page})

        return Response(transform_movies_list(movies))
    except requests.exceptions.RequestException as ex:
        return tmdb_error_handler(ex)

def upcoming_movies(page=1):
    try:
        movies = apiClient("movie/upcoming", params={"page": page})

        return Response(transform_movies_list(movies))
    except requests.exceptions.RequestException as ex:
        return tmdb_error_handler(ex)

def popular_movies(page=1):
    try:
        movies = apiClient("movie/popular", params={"page": page})

        return Response(transform_movies_list(movies))
    except requests.exceptions.RequestException as ex:
        return tmdb_error_handler(ex)

def movies_genres(genre_id, page=1):
    try:
        movies = apiClient("discover/movie", params={"page": page, "with_genres": genre_id, "sort_by": "popularity.desc"})
        return Response(transform_movies_list(movies))
    except requests.exceptions.RequestException as ex:
        return tmdb_error_handler(ex)