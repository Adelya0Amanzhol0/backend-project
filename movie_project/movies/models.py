from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)


class Actor(models.Model):
    name = models.CharField(max_length=100)
    birth_year = models.IntegerField()


class Movie(models.Model):
    title = models.CharField(max_length=200)
    year = models.IntegerField()

    rating = models.DecimalField(max_digits=3, decimal_places=1)

    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE
    )

    actors = models.ManyToManyField(Actor)

    created_at = models.DateTimeField(auto_now_add=True)

    is_published = models.BooleanField(default=True)
    duration = models.IntegerField(null=True, blank=True)


class Review(models.Model):

    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE
    )

    review = models.TextField()

    score = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)


class MovieDetail(models.Model):

    movie = models.OneToOneField(
        Movie,
        on_delete=models.CASCADE
    )

    description = models.TextField(blank=True, null=True)

    budget = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
