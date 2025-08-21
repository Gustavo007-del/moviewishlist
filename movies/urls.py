from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list_view, name='movie_list'),
    path('movies/<int:movie_id>/', views.movie_detail_view, name='movie_detail'),
    path('login/', views.login_view, name='login'),  # Ensure this view exists
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('my_profile/', views.my_profile_view, name='my_profile'),
    path('edit_profile/', views.edit_profile_view, name='edit_profile'),
    path('favorites/', views.favorite_movies_view, name='fav_movies'),
]
