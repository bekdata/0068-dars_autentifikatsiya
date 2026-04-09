from rest_framework import serializers
from .models import Category, Product
from django.contrib.auth.models import User

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
        # Mana shu qatorni qo'shing:
        ref_name = "CustomUserSerializer"

class ProductSerializer(serializers.ModelSerializer):
    # Bog'langan ma'lumotlarni chiqarish usullari
    category_name = serializers.ReadOnlyField(source='category.name')
    author = UserSerializer(read_only=True) # Muallif ma'lumotlarini JSONda chiroyli chiqarish

    class Meta:
        model = Product
        fields = [
            'id', 'author', 'category', 'category_name',
            'title', 'description', 'price',
            'region', 'created_at'
        ]
        # author maydoni perform_create orqali avtomatik to'ldiriladi,
        # shuning uchun foydalanuvchidan so'ralmaydi
        read_only_fields = ['author', 'created_at']