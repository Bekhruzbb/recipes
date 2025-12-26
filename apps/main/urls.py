from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('contacts/', views.contacts_page, name='contacts'),
    path('recipes/', views.show_recipes_page, name='recipes'),
    path('about-us/', views.show_about_page, name='about'),
    path('recipe/<slug:recipe_slug>/', views.show_recipe_detail, name='recipe-detail'),
    path('recipe_form', views.create_form, name='form'),
    path('recipe/<slug:recipe_slug>/delete/', views.RecipeDelete.as_view(), name='delete-recipe'),
    path('recipe/<slug:recipe_slug>/update/', views.RecipeUpdate.as_view(), name='update-recipe'),
    path('search/', views.search, name='search')
]