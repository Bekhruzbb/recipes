from django.contrib import admin
from . import models
# Register your models here.


class HomeSliderAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'created_at']
    list_display_links = ['id', 'title']
    list_filter = ['created_at']


class RecipePhotoInline(admin.TabularInline):
    model = models.PostPhoto


@admin.register(models.RecipePost)
class RecipeAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    inlines = [RecipePhotoInline]


# admin.site.register(models.HomeSlider, HomeSliderAdmin)
# admin.site.register(models.RecipePost)
admin.site.register(models.PostPhoto)
admin.site.register(models.Comment)
