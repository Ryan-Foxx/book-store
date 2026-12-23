from apps.books.models import Category
from rest_framework import serializers


class CategoryListSerializer(serializers.ModelSerializer):
    books_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ("id", "title", "avatar", "books_count")


class CategoryDetailSerializer(serializers.ModelSerializer):
    books_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ("id", "title", "avatar", "description", "books_count")
