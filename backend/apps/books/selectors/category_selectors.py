from apps.books.models import Category
from django.db.models import Count, Q

def get_public_category_list_queryset():
    return (
        Category.objects.annotate(
            books_count=Count("books", filter=Q(books__is_active=True), distinct=True),
        )
        .only("id", "title", "avatar")
        .order_by("-created_at")
    )


def get_public_category_detail_queryset():
    return Category.objects.annotate(
        books_count=Count("books", filter=Q(books__is_active=True), distinct=True),
    ).only("id", "title", "avatar", "description")


def get_admin_category_queryset():
    return Category.objects.all().order_by("-modified_at")
