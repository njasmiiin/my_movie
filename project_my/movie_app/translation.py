from modeltranslation.translator import TranslationOptions,register
from .models import (Category,Country,Director,Actor,Genre,Movie,MovieLanguage)


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(Director)
class DirectorTranslationOptions(TranslationOptions):
    fields = ('director_name','bio')

@register(Actor)
class ActorTranslationOptions(TranslationOptions):
    fields = ('actor_name','bio')

@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name',)

@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('movie_name','slogan','descriptions')

@register(MovieLanguage)
class MovieLanguageTranslationOptions(TranslationOptions):
    fields = ('language',)
