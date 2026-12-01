from rest_framework import serializers
from .models import Watchlist, CustomList, Movie

class WatchlistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Watchlist
        fields = ["id", "movie_id", "movie_title", "poster_url"]

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ["id", "movie_id", "movie_title", "poster_url"]

        extra_kwargs = {
            "movie_id": {"validators": []}
        }

class CustomListSerializer(serializers.ModelSerializer):
    movies = MovieSerializer(many=True, read_only=True)
    class Meta:
        model = CustomList
        fields = ["id", "list_name", "movies"]