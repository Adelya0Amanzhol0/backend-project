from django.shortcuts import render

movies_data = [
    {"id":1,"title":"Inception","year":2010,"genre":"Sci-Fi"},
    {"id":2,"title":"Interstellar","year":2014,"genre":"Sci-Fi"},
    {"id":3,"title":"Titanic","year":1997,"genre":"Drama"},
]

actors_list = [
    "Leonardo DiCaprio",
    "Matthew McConaughey",
    "Kate Winslet"
]


def home(request):
    return render(request, "home.html")


def movies(request):
    return render(request, "movies.html", {"movies": movies_data})


def movie_detail(request, id):
    movie = None

    for m in movies_data:
        if m["id"] == id:
            movie = m

    return render(request, "movie_detail.html", {"movie": movie})


def actors(request):
    return render(request, "actors.html", {"actors": actors_list})

from django.shortcuts import render

def home(request):
    return render(request, 'movies/home.html')

def movies_list(request):
    return render(request, 'movies/movies.html')

def movie_detail(request, id):
    return render(request, 'movies/movie_detail.html', {'movie_id': id})

def actors_list(request):
    return render(request, 'movies/actors.html')