from django.db import models
from apps.common.models import BasedTimedModel
from django.contrib.auth.models import User
# Create your models here.


class HomeSlider(BasedTimedModel):
    title = models.CharField(max_length=30, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание')
    image = models.ImageField(upload_to='slider/', verbose_name='Фото')

    class Meta:
        verbose_name = 'слайд'
        verbose_name_plural = 'слайды'

    def __str__(self):
        return self.title


class RecipePost(BasedTimedModel):
    title = models.CharField(max_length=50, verbose_name='Заголовок')
    slug = models.SlugField(unique=True, help_text='Не пиши сюда', verbose_name='Слаг', blank=True)
    short_description = models.CharField(max_length=40, blank=True, verbose_name='Краткое описание')
    full_description = models.TextField(verbose_name='Полное описание')
    preview = models.ImageField(upload_to='recipes/preview', null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes', verbose_name='Автор')

    class Meta:
        verbose_name = 'Пост рецепта'
        verbose_name_plural = 'Пост рецептов'


def get_image_path(instance, filename):
    return f'posts/photos/{instance.recipe.slug}/{filename}'


class PostPhoto(BasedTimedModel):
    img = models.ImageField(upload_to=get_image_path, verbose_name='Фото')
    recipe = models.ForeignKey(RecipePost, on_delete=models.CASCADE, related_name='images', null=True, blank=True)

    class Meta:
        verbose_name = 'Фото поста'


class Comment(BasedTimedModel):
    text = models.TextField()
    recipe = models.ForeignKey(RecipePost, on_delete=models.CASCADE, null=True, related_name='comment', verbose_name='Комментарий поста')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comment_recipes', verbose_name='Автор')

    class Meta:
        verbose_name = 'Комментарий рецепта: '
        verbose_name_plural = 'Комментарии рецептов: '

