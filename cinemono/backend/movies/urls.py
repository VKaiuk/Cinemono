from django.urls import path

from .views import (
    TrendingView,
    UpcomingView,
    PopularView,
    MovieSearchView,
    MoviesByGenreView,
    NowPlayingView
)

urlpatterns = [
    path("trending/", TrendingView.as_view(), name="trending"),
    path("popular/", PopularView.as_view(), name="popular"),
    path("upcoming/", UpcomingView.as_view(), name="upcoming"),
    path("now-playing/", NowPlayingView.as_view(), name="now-playing"),
    path("search/", MovieSearchView.as_view(), name="search"),
    path("genre/<int:id>/", MoviesByGenreView.as_view(), name="movie-genre"),
]