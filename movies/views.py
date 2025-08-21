from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Movie, FavoriteMovie

def movie_list_view(request):
    movies = Movie.objects.all()
    
    # Search functionality
    search_query = request.GET.get('q', '')
    if search_query:
        movies = movies.filter(title__icontains=search_query)
    
    return render(request, "movies/movielists.html", {"movies": movies})

def movie_detail_view(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, "movies/movie_detail_page.html", {"movie": movie})

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("movie_list")
    return render(request, "movies/login.html")

def register_view(request):
    return render(request, "movies/registration.html")

def logout_view(request):
    logout(request)
    return redirect("login")

@login_required
def my_profile_view(request):
    return render(request, "movies/my_profile.html")

@login_required
def edit_profile_view(request):
    return render(request, "movies/edit_profile.html")

@login_required
def favorite_movies_view(request):
    favorites = FavoriteMovie.objects.filter(user=request.user)
    return render(request, "movies/fav_movies.html", {"favorites": favorites})
