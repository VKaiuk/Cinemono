from django.db import models
from django.conf import settings
# Create your models here.


class Watchlist(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="watchlist"
    )
    movie_id=models.IntegerField()
    movie_title = models.CharField(max_length=255)
    poster_url = models.URLField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields = ['user','movie_id'],
                name = "unique_watchlist_movie"
            )
        ]

    def __str__(self):
        return f"Watchlist - {self.user.username}"

class Movie(models.Model):
    movie_id = models.IntegerField(unique=True)
    movie_title = models.CharField(max_length=255)
    poster_url = models.URLField()

    def __str__(self):
        return self.movie_title
    
class CustomList(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="custom_list"
    )

    list_name = models.CharField(max_length=50)
    movies = models.ManyToManyField(
        Movie,
        blank=True,
        related_name='custom_list'
    )

    def __str__(self):
        return f"{self.list_name} - {self.user.username}"
