from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie, Director   
from .forms import MovieForm, DirectorForm


def index(request):
    movies = Movie.objects.all()
    directors = Director.objects.all()
    context = {
        'movies_list': movies,
        'directors_list': directors
    }
    return render(request, "filmesCrud/index.html", context)


def create_movie(request):
    form = MovieForm(request.POST)

    if form.is_valid():
        form.save()
        return redirect('index')
    
    return render(request, 'filmesCrud/movie_form.html', {'form': form})

def update_movie(request, id):
    movie = get_object_or_404(Movie, id=id)
    form = MovieForm(request.POST, instance=movie)

    if form.is_valid():
        form.save()
        return redirect('index')

    return render(request, 'filmesCrud/movie_form.html', {'form': form})

def delete_movie(request, id):
    movie = get_object_or_404(Movie, id=id)

    if request.method == 'POST':
        movie.delete()
        return redirect('index')

    return render(request, 'filmesCrud/movie_confirm_delete.html', {'movie': movie})


def create_director(request):
    form = DirectorForm(request.POST)

    if form.is_valid():
        form.save()
        return redirect('index')
    
    return render(request, 'filmesCrud/director_form.html', {'form': form})


def update_director(request, id):
    director = get_object_or_404(Director, id=id)
    form = DirectorForm(request.POST, instance=director)

    if form.is_valid():
        form.save()
        return redirect('index')

    return render(request, 'filmesCrud/director_form.html', {'form': form})



def delete_director(request, id):
    director = get_object_or_404(Director, id=id)

    if request.method == 'POST':
        director.delete()
        return redirect('index')

    return render(request, 'filmesCrud/director_delete.html', {'director': director})