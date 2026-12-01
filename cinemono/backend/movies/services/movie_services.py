BASE_POSTER_URL = "https://image.tmdb.org/t/p/w500"
BASE_BACKDROP_URL = "https://image.tmdb.org/t/p/original"
PLACEHODLER_IMAGE = "https://via.placeholder.com/500x750?text=No+Image"

def transform_movie(movie):
    poster_path = movie.get("poster_path")
    backdrop_path = movie.get("backdrop_path")

    return {
        "movie_id": movie.get("id"),
        "movie_title": movie.get("title"),
        "original_title": movie.get("original_title"),
        "description": movie.get("overview"),
        "release_date": movie.get("release_date"),
        "vote_average": movie.get("vote_average"),
        "vote_count": movie.get("vote_count"),
        "poster_url": (
                f"{BASE_POSTER_URL}{poster_path}" if poster_path else PLACEHODLER_IMAGE
        ),
        "backdrop_url": (
                f"{BASE_BACKDROP_URL}{backdrop_path}" if backdrop_path else PLACEHODLER_IMAGE
        ),
    }

def transform_movies_list(data):
    return {
        "page": data.get("page"),
        "total_pages": data.get("total_pages"),
        "total_results": data.get("total_results"),
        "results": [
            transform_movie(movie) for movie in data.get("results", [])
        ]
    }