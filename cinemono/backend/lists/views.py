from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action

from .serializers import CustomListSerializer, WatchlistSerializer, MovieSerializer
from .models import CustomList, Movie, Watchlist
# Create your views here.

class WatchlistView(ModelViewSet):
    permission_classes = (IsAuthenticated,)
    serializer_class = WatchlistSerializer
    lookup_field = 'movie_id'

    def get_queryset(self):
        return Watchlist.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        watchlist, created = Watchlist.objects.get_or_create(
            user=request.user,
            movie_id = serializer.validated_data['movie_id'],
            defaults={
                "movie_title": serializer.validated_data["movie_title"],
                "poster_url": serializer.validated_data["poster_url"]
            }
        )

        if not created:
            return Response(
                {"error": "Movie already exists in your watchlist"},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            self.get_serializer(watchlist).data,
            status=status.HTTP_201_CREATED
        )     
        

class CustomListView(ModelViewSet):
    permission_classes = (IsAuthenticated,)
    serializer_class = CustomListSerializer

    def get_queryset(self):
        return CustomList.objects.filter(user=self.request.user).prefetch_related("movies")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'], url_path='add-movie')
    def add_movie(self, request, pk=None):
        custom_list = self.get_object()

        serializer = MovieSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        movie_id = serializer.validated_data['movie_id']

        movie, _ = Movie.objects.get_or_create(
            movie_id = movie_id,
            defaults={
                "movie_title": serializer.validated_data['movie_title'],
                "poster_url": serializer.validated_data['poster_url']
            }
        )

        if custom_list.movies.filter(movie_id=movie_id).exists():
            return Response(
                {"error": "Movie already exists in this list"},
                status=status.HTTP_409_CONFLICT
            )
        custom_list.movies.add(movie)

        return Response(
            MovieSerializer(movie).data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=["delete"], url_path='remove-movie')
    def remove_movie(self, request, pk=None):
        custom_list = self.get_object()
        movie_id = request.data.get("movie_id")
        movie = custom_list.movies.filter(movie_id=movie_id).first()

        if movie is None:
            return Response(
                {"error": "Movie is not in the list"},
                status=status.HTTP_404_NOT_FOUND
            )
        
        custom_list.movies.remove(movie)

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )







