from django.shortcuts import render
from .models import Recipe

def main(request):
    # Беремо 10 випадкових записів з бази даних
    # order_by('?') перемішує записи, а [:10] бере перші 10
    random_recipes = Recipe.objects.order_by('?')[:10]
    
    # Передаємо їх у шаблон під назвою 'recipes'
    return render(request, 'main.html', {'recipes': random_recipes})
