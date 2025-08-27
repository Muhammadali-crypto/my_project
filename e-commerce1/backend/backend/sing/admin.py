# sing/admin.py
import requests
from django.contrib import admin
from .models import Product
from .serializers import ProductSerializer

class ProductAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        try:
            serializer = ProductSerializer(obj)
            response = requests.post(
                'http://localhost:3000/api/products',
                json=serializer.data,
                timeout=5
            )
            response.raise_for_status()
            print('✅ Продукт успешно отправлен на фронт')
        except Exception as e:
            print(f'⚠️ Ошибка при отправке на фронт: {e}')

admin.site.register(Product, ProductAdmin)
