from .models import (UserProfile, Country, Director, Actor, Genre, Movie, MovieLanguages,
                     Moments, Rating, Favorite, FavoriteMovie, History)
from  rest_framework import serializers


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']


class DirectorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'director_name']


class ActorSerializer(serializers.ModelSerializer):
     class Meta:
        model = Actor
        fields = ['id', 'actor_name']


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id','genre_name']


class MovieListSerializer(serializers.ModelSerializer):
    year = serializers.DateField(format='%y')
    country = CountrySerializers(many=True)
    genre = GenreSerializer(many=True)

    class Meta:
        model = Movie
        fields = ['id', 'movie_name', 'movie_image', 'year', 'country', 'genre', 'status_movie']

class MovieLanguagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['id', 'language', 'video']


class MomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie_moments']


class MovieDetailSerializer(serializers.ModelSerializer):
    year = serializers.DateField(format='%d-%m-%Y')
    country = CountrySerializers(many=True)
    director = DirectorSerializers(many=True)
    actor = ActorSerializer(many=True)
    genre = GenreSerializer(many=True)
    videos = MovieLanguagesSerializer(many=True, read_only=True)
    images = MomentsSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()


    class Meta:
        model = Movie
        fields = [
            'movie_name', 'year', 'country', 'director', 'actor',
            'types', 'movie_time', 'movie_image', 'description',
            'status_movie', 'genre', 'videos', 'images', 'get_avg_rating', 'get_count_people'
        ]

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()


class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = '__all__'


class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'



class FavoriteMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'


class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'




