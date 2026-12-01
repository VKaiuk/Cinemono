from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle
from rest_framework.permissions import AllowAny
from .services.movies_api import trending_movies, popular_movies, upcoming_movies, movie_search, now_playing_movies, movies_genres
# Create your views here.

class TMDBProxy(APIView):
    permission_classes = (AllowAny,)
    throttle_classes = [UserRateThrottle, AnonRateThrottle]

class TrendingView(TMDBProxy):
    def get(self, request):
        return trending_movies()

class UpcomingView(TMDBProxy):
    def get(self, request):
        return upcoming_movies()

class PopularView(TMDBProxy):
    def get(self, request):
        return popular_movies()

class NowPlayingView(TMDBProxy):
    def get(self, request):
        return now_playing_movies()

class MoviesByGenreView(TMDBProxy):
    def get(self, request, id):
        return movies_genres(id)

class MovieSearchView(TMDBProxy):
    def get(self, request):
        query = request.query_params.get("query")
        return movie_search(query)