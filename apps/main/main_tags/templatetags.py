from django.template.library import Library
from ..models import RecipePost

register = Library()


@register.simple_tag()
def get_recipes():
    return RecipePost.objects.all()
