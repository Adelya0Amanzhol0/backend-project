from django.shortcuts import render
from .models import Movie

def movie_list_view(request):
    movies = Movie.objects.prefetch_related('actors', 'reviews').all()
    
    context = {
        'movies': movies
    }
    
    return render(request, 'movies/movie_list.html', context)