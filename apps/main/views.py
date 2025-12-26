from django.shortcuts import render, redirect
from django.views.generic import UpdateView, DeleteView
from .models import HomeSlider, RecipePost, Comment, PostPhoto
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .forms import RecipeForm
from django.utils.text import slugify


# Create your views here.


def home_page(request):
    slides = HomeSlider.objects.all()
    recipes = RecipePost.objects.all()

    paginator = Paginator(recipes, 3)
    page = request.GET.get('page')
    recipes = paginator.get_page(page)
    context = {
        'slides': slides,
        'recipes': recipes
    }
    return render(request, 'main/index.html', context)


@login_required(login_url='login')
def create_form(request):
    if request.method == 'POST':
        form = RecipeForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            slug = slugify(post.title)
            count = 1
            while RecipePost.objects.filter(slug=slug).exists():
                slug = f'{slug}-{count}'
                count += 1
            post.slug = slug
            post.save()

            img = request.FILES.getlist('img')
            if img:
                for photo in img:
                    PostPhoto.objects.create(
                        recipe=post,
                        img=photo
                    )

            return redirect('recipe-detail', recipe_slug=post.slug)
    else:
        form = RecipeForm()

    context = {
        'form': form,
        'page_title': 'Send form'
    }
    return render(request, 'main/recipe_form.html', context)


def contacts_page(request):
    return render(request, 'main/contacts.html')


def show_recipes_page(request):
    recipes = RecipePost.objects.all()
    context = {
        'recipes': recipes
    }
    return render(request, 'main/recipes.html', context)


def show_recipe_detail(request, recipe_slug):
    recipe = RecipePost.objects.get(slug=recipe_slug)
    user = request.user
    if request.method == 'POST':
        user_comment = request.POST.get('comment')
        comment = Comment.objects.create(
            text=user_comment,
            recipe=recipe,
            author=user
        )
        return redirect('recipe-detail', recipe_slug)

    context = {
        'recipe': recipe
    }
    return render(request, 'main/recipe_page.html', context)


class RecipeDelete(DeleteView):
    model = RecipePost
    template_name = 'main/recipe_confirm_delete.html'
    success_url = '/'
    slug_url_kwarg = 'recipe_slug'


class RecipeUpdate(UpdateView):
    model = RecipePost
    template_name = 'main/recipe_form.html'
    form_class = RecipeForm
    slug_field = 'slug'
    slug_url_kwarg = 'recipe_slug'
    success_url = '/'


def show_about_page(request):
    return render(request, 'main/about.html')


from django.db.models import Q


def search(request):
    query = request.GET.get('q')
    if not query:
        recipes = RecipePost.objects.all()
    else:
        recipes = RecipePost.objects.filter(Q(title__iregex=query) | Q(full_description__iregex=query)
                                            | Q(short_description__iregex=query))
    context = {
        'recipes': recipes
    }
    return render(request, 'main/search.html', context)
