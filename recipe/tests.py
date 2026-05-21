from django.test import TestCase
from django.urls import reverse
from .models import Category, Recipe

class RecipeViewsTest(TestCase):
    def setUp(self):
        # Створюємо одну тестову категорію
        self.test_category = Category.objects.create(name="Desserts")
        
        # Створюємо 12 рецептів, прив'язаних до цієї категорії.
        # Робимо саме 12, щоб потім перевірити, чи головна сторінка дійсно обрізає список до 10.
        for i in range(12):
            Recipe.objects.create(
                title=f"Test Recipe {i}",
                description="Test Desc",
                instructions="Test Inst",
                ingredients="Test Ingr",
                category=self.test_category
            )