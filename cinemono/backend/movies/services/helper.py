import requests
from rest_framework import status
from rest_framework.response import Response

def tmdb_error_handler(exception):

    if isinstance(exception, requests.exceptions.Timeout):
        return Response(
            {"error": "Movie service is timed out"},
            status=status.HTTP_504_GATEWAY_TIMEOUT
        )
    
    return Response(
        {"error": "Unable to retrieve movies"},
        status=status.HTTP_404_NOT_FOUND
    )