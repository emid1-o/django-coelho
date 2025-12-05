from django import forms
from .models import Movie, Director

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['movie_name', 'pub_date', 'director_name']
    
class DirectorForm(forms.ModelForm):
    class Meta:
        model = Director
        fields = ['name', 'movies_made', 'director_age']