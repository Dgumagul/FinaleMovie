from .views import (UserProfileViewSet, CountryViewSet,
                    DirectorViewSet, ActorViewSet,
                    GenreViewSet, MovieListAPView, MovieDetailAPView,
                    MomentsViewSet,
                    RatingViewSet, FavoriteViewSet,FavoriteMovieViewSet,
                    HistoryViewSet)
from rest_framework import routers
from django.urls import path, include


router = routers.DefaultRouter()
router.register(r'users',UserProfileViewSet)
router.register(r'country', CountryViewSet)
router.register(r'director', DirectorViewSet)
router.register(r'actor', ActorViewSet)
router.register(r'genre', GenreViewSet)
router.register(r'moments', MomentsViewSet)
router.register(r'favorite_item', FavoriteMovieViewSet)
router.register(r'rating', RatingViewSet)
router.register(r'favorite', FavoriteViewSet)
router.register(r'history',HistoryViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('movie/', MovieListAPView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailAPView.as_view(), name='movie_detail'),

]
