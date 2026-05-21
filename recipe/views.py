from django.shortcuts import render
from .models import Recipe

def main(request):
    # Беремо 10 випадкових записів з бази даних
    # order_by('?') перемішує записи, а [:10] бере перші 10
    random_recipes = Recipe.objects.order_by('?')[:10]
    
    # Передаємо їх у шаблон під назвою 'recipes'
    return render(request, 'main.html', {'recipes': random_recipes})

# pk (primary key) - це id категорії, який прийде з URL-адреси
def category_detail(request, pk):
    # Шукаємо в базі всі рецепти, у яких id категорії співпадає з pk
    category_recipes = Recipe.objects.filter(category_id=pk)
    
    # Передаємо ці рецепти у шаблон.
    return render(request, 'category_detail.html', {'category': category_recipes})
