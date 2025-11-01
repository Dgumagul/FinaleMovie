from .models import (UserProfile, Country, Director, Actor,
                     Genre, Movie, MovieLanguages,
                     Moments, Rating, Favorite, FavoriteMovie, History)
from  .serializers import (UserProfileSerializer,CountrySerializers, DirectorSerializers,ActorSerializer,
                           GenreSerializer, MovieDetailSerializer, MovieListSerializer,
                           MovieLanguagesSerializer, MomentsSerializer,
                           RatingSerializer, FavoriteSerializer, FavoriteMovieSerializer,
                           HistorySerializer)
from rest_framework import viewsets, generics

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializers


class DirectorViewSet(viewsets.ModelViewSet):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializers


class ActorViewSet(viewsets.ModelViewSet):
    queryset = (Actor.objects.all())
    serializer_class = ActorSerializer

class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class MovieListAPView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializer

class MovieDetailAPView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializer


class MovieLanguagesViewSet(viewsets.ModelViewSet):
    queryset = MovieLanguages.objects.all()
    serializer_class = MovieLanguagesSerializer


class MomentsViewSet(viewsets.ModelViewSet):
    queryset = Moments.objects.all()
    serializer_class = MomentsSerializer


class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer


class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer


class FavoriteMovieViewSet(viewsets.ModelViewSet):
    queryset = FavoriteMovie.objects.all()
    serializer_class = FavoriteMovieSerializer


class HistoryViewSet(viewsets.ModelViewSet):
    queryset = History.objects.all()
    serializer_class = HistorySerializer

















