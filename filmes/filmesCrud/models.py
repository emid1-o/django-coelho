from django.db import models

class Movie(models.Model):
    movie_name = models.CharField(max_length=100)
    pub_date = models.IntegerField(default=None)
    director_name = models.CharField(max_length=60)

    def __str__(self):
        return self.movie_name

class Director(models.Model):
    name = models.CharField(max_length=60)
    movies_made = models.IntegerField(default=0)
    director_age = models.IntegerField(default=None)

    def __str__(self):
        return self.name