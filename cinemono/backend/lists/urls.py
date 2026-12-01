from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WatchlistView, CustomListView
router = DefaultRouter()

router.register("watchlist", WatchlistView, basename='watchlist')
router.register("custom-lists", CustomListView, basename='custom-list')

urlpatterns = [
    path("", include(router.urls))
]