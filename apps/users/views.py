from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from .forms import LoginForm, RegistrationForm
from apps.main.models import RecipePost
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
# Create your views here.


def show_registration_page(request):
    if request.method == 'POST':
        form = RegistrationForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistrationForm()
    context = {
        'form': form
    }
    return render(request, 'users/registration.html', context)


@login_required(login_url='login')
def show_profile_page(request):
    return render(request, 'users/profile.html')


def show_login_page(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()
    context = {
        'form': form
    }
    return render(request, 'users/login.html', context)


def get_paginated_objects(request):
    recipes = RecipePost.objects.all()
    paginator = Paginator(recipes, 3)
    page = request.GET.get('page')
    recipes = paginator.get_page(page)
    context = {
        'recipes': recipes
    }
    return render(request, 'users/profile.html', context)


def logout_page(request):
    logout(request)
    return redirect('home')
