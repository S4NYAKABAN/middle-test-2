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

    def test_main_view(self):
        # Імітуємо запит користувача на головну сторінку
        response = self.client.get(reverse('main'))
        
        # Перевіряємо, чи успішно завантажилась сторінка (код 200 - OK)
        self.assertEqual(response.status_code, 200)
        
        # Перевіряємо, чи правильний HTML-шаблон використано
        self.assertTemplateUsed(response, 'main.html')
        
        # Перевіряємо, чи передались 'recipes' у шаблон
        self.assertTrue('recipes' in response.context)
        
        # Найголовніше: перевіряємо, чи рецептів рівно 10 
        self.assertEqual(len(response.context['recipes']), 10)


    def test_category_detail_view(self):
        # Імітуємо запит на сторінку категорії, передаючи id нашої тестової категорії
        response = self.client.get(reverse('category_detail', args=[self.test_category.id]))
        
        # Перевіряємо статус
        self.assertEqual(response.status_code, 200)
        
        # Перевіряємо шаблон
        self.assertTemplateUsed(response, 'category_detail.html')
        
        # Перевіряємо, чи передалась змінна 'category'
        self.assertTrue('category' in response.context)
        
        # Перевіряємо, чи повернулися всі 12 рецептів, які ми створили для цієї категорії в setUp
        self.assertEqual(len(response.context['category']), 12)