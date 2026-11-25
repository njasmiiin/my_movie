from rest_framework import routers
from django.urls import path,include
from .views import (UserProfileListApiView,UserProfileDetailApiView, CategoryListApiView, CategoryDetailApiView, CountryListApiView,CountryDetailApiView, DirectorListApiView,DirectorDetailApiView,
                    ActorListSerializer,ActorDetailApiView,
                    GenreListApiView, GenreDetailApiView, MovieListApiView, MovieDetailApiView,ReviewCreateApiView,ReviewEditApiView,
                    FavoriteViewsets, FavoriteItemViewsets,HistoryApiView, ActorListApiView, ActorDetailApiView,RegisterView,LoginView,LogoutView)


router = routers.SimpleRouter()

router.register(r'favorite',FavoriteViewsets)
router.register(r'favorite_item',FavoriteItemViewsets)


urlpatterns = [
    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),
    path('',include(router.urls)),
    path('user/', UserProfileListApiView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailApiView.as_view(), name='user_detail'),
    path('category/', CategoryListApiView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailApiView.as_view(), name='category_detail'),
    path('genre/', GenreListApiView.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailApiView.as_view(), name='genre_detail'),
    path('actor/', ActorListApiView.as_view(), name='actor_list'),
    path('actor/<int:pk>/', ActorDetailApiView.as_view(), name='actor_detail'),
    path('director/', DirectorListApiView.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailApiView.as_view(), name='director_detail'),
    path('country/', CountryListApiView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailApiView.as_view(), name='country_detail'),
    path('movie/', MovieListApiView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailApiView.as_view(), name='movie_detail'),
    path('history/', HistoryApiView.as_view(), name='movie_history'),
    path('review/', ReviewCreateApiView.as_view(), name='review_create'),
    path('review/<int:pk>/', ReviewEditApiView.as_view(), name='review_edit'),


]