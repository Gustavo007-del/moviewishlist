from django.contrib import admin
from .models import Movie, Profile, FavoriteMovie

admin.site.register(Movie)
admin.site.register(Profile)
admin.site.register(FavoriteMovie)

