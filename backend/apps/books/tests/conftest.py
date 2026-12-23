import datetime

import pytest
from apps.books.models import (
    Author,
    Award,
    Book,
    BookDetail,
    Category,
    Comment,
    Favorite,
    Language,
    Publisher,
    Rating,
    Translator,
)
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient

User = get_user_model()


# =========== Factories ===========
@pytest.fixture
def user_factory(db):
    counter = {"value": 0}

    def create_user(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        defaults = {
            "username": f"user{index}",
            "email": f"user{index}@example.com",
            "phone_number": f"0912000{index:04d}",
            "password": "testpass123",
            "role": User.ROLE_CHOICE_CUSTOMER,
        }
        defaults.update(kwargs)

        return User.objects.create_user(**defaults)

    return create_user


@pytest.fixture
def author_factory(db):
    counter = {"value": 0}

    def create_author(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        defaults = {
            "name": f"Author {index}",
            "about": f"About Author {index}",
            "biography": f"Biography Author {index}",
            "avatar": None,
        }
        defaults.update(kwargs)

        return Author.objects.create(**defaults)

    return create_author


@pytest.fixture
def award_factory(db):
    counter = {"value": 0}

    def create_award(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        defaults = {
            "title": f"Award {index}",
            "year_received": None,
        }
        defaults.update(kwargs)

        return Award.objects.create(**defaults)

    return create_award


@pytest.fixture
def translator_factory(db):
    counter = {"value": 0}

    def create_translator(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        defaults = {
            "name": f"Translator {index}",
            "about": f"About Translator {index}",
            "avatar": None,
        }
        defaults.update(kwargs)

        return Translator.objects.create(**defaults)

    return create_translator


@pytest.fixture
def publisher_factory(db):
    counter = {"value": 0}

    def create_publisher(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        defaults = {
            "name": f"Publisher {index}",
            "about": f"About Publisher {index}",
            "avatar": None,
        }
        defaults.update(kwargs)

        return Publisher.objects.create(**defaults)

    return create_publisher


@pytest.fixture
def category_factory(db):
    counter = {"value": 0}

    def create_category(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        defaults = {
            "title": f"Category {index}",
            "avatar": None,
            "description": f"Description for category {index}",
        }
        defaults.update(kwargs)

        return Category.objects.create(**defaults)

    return create_category


@pytest.fixture
def language_factory(db):
    counter = {"value": 0}

    def create_language(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        defaults = {
            "name": f"Language {index}",
        }
        defaults.update(kwargs)

        return Language.objects.create(**defaults)

    return create_language


@pytest.fixture
def book_factory(db, language_factory):
    counter = {"value": 0}

    def create_book(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        authors = kwargs.pop("authors", None)
        translators = kwargs.pop("translators", None)
        categories = kwargs.pop("category", None)

        if "language" not in kwargs:
            kwargs["language"] = language_factory()

        defaults = {
            "name": f"Book {index}",
            "price": 50000,
            "number_of_pages": 200,
            "publication_date": datetime.date(2025, 1, 1),
            "inventory": 10,
            "is_active": True,
            "avatar": None,
        }
        defaults.update(kwargs)

        book = Book.objects.create(**defaults)

        if authors is not None:
            book.authors.set(authors)
        if translators is not None:
            book.translators.set(translators)
        if categories is not None:
            book.category.set(categories)

        return book

    return create_book


@pytest.fixture
def book_detail_factory(db, book_factory):
    counter = {"value": 0}

    def create_book_detail(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        if "book" not in kwargs:
            kwargs["book"] = book_factory()

        defaults = {
            "order": index,
            "section_type": BookDetail.SECTION_TYPE_TEXT,
            "text": f"Sample detail text {index}",
            "image": None,
        }
        defaults.update(kwargs)

        return BookDetail.objects.create(**defaults)

    return create_book_detail


@pytest.fixture
def comment_factory(db, user_factory, book_factory):
    counter = {"value": 0}

    def create_comment(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        if "user" not in kwargs:
            kwargs["user"] = user_factory()
        if "book" not in kwargs:
            kwargs["book"] = book_factory()

        defaults = {
            "body": f"This is comment number {index}.",
            "status": Comment.COMMENT_STATUS_WAITING,
        }
        defaults.update(kwargs)

        return Comment.objects.create(**defaults)

    return create_comment


@pytest.fixture
def favorite_factory(db, user_factory, book_factory):
    counter = {"value": 0}

    def create_favorite(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        if "user" not in kwargs:
            kwargs["user"] = user_factory()

        if "book" not in kwargs:
            kwargs["book"] = book_factory()

        return Favorite.objects.create(**kwargs)

    return create_favorite


@pytest.fixture
def rating_factory(db, user_factory, book_factory):
    counter = {"value": 0}

    def create_rating(**kwargs):
        counter["value"] += 1
        index = counter["value"]

        if "user" not in kwargs:
            kwargs["user"] = user_factory()

        if "book" not in kwargs:
            kwargs["book"] = book_factory()

        defaults = {
            "score": 5,
        }
        defaults.update(kwargs)

        return Rating.objects.create(**defaults)

    return create_rating


# =========== Users ===========
@pytest.fixture
def owner_user(user_factory):
    return user_factory(role=User.ROLE_CHOICE_OWNER)


@pytest.fixture
def admin_user(user_factory):
    return user_factory(role=User.ROLE_CHOICE_ADMIN)


@pytest.fixture
def customer_user(user_factory):
    return user_factory(role=User.ROLE_CHOICE_CUSTOMER)


# =========== Clients ===========
@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def owner_client(api_client, owner_user):
    api_client.force_authenticate(user=owner_user)
    return api_client


@pytest.fixture
def admin_client(api_client, admin_user):
    api_client.force_authenticate(user=admin_user)
    return api_client


@pytest.fixture
def customer_client(api_client, customer_user):
    api_client.force_authenticate(user=customer_user)
    return api_client


# =========== Public Routes ===========
@pytest.fixture
def public_author_list_url():
    return reverse("public-author-list")


@pytest.fixture
def public_author_detail_url():
    def url(author_id):
        return reverse("public-author-detail", kwargs={"pk": author_id})

    return url


@pytest.fixture
def public_translator_list_url():
    return reverse("public-translator-list")


@pytest.fixture
def public_translator_detail_url():
    def url(translator_id):
        return reverse("public-translator-detail", kwargs={"pk": translator_id})

    return url


@pytest.fixture
def public_publisher_list_url():
    return reverse("public-publisher-list")


@pytest.fixture
def public_publisher_detail_url():
    def url(publisher_id):
        return reverse("public-publisher-detail", kwargs={"pk": publisher_id})

    return url


@pytest.fixture
def public_category_list_url():
    return reverse("public-category-list")


@pytest.fixture
def public_category_detail_url():
    def url(category_id):
        return reverse("public-category-detail", kwargs={"pk": category_id})

    return url


@pytest.fixture
def public_book_list_url():
    return reverse("public-book-list")


@pytest.fixture
def public_book_detail_url():
    def url(book_id):
        return reverse("public-book-detail", kwargs={"pk": book_id})

    return url


@pytest.fixture
def public_comment_list_url():
    return lambda book_id: f"/api/v1/public/books/{book_id}/comments/"


# =========== Admin Routes ===========
@pytest.fixture
def admin_author_list_url():
    return reverse("admin-author-list")


@pytest.fixture
def admin_author_detail_url():
    def url(author_id):
        return reverse("admin-author-detail", kwargs={"pk": author_id})

    return url


@pytest.fixture
def admin_award_list_url():
    return reverse("admin-award-list")


@pytest.fixture
def admin_award_detail_url():
    def url(award_id):
        return reverse("admin-award-detail", kwargs={"pk": award_id})

    return url


@pytest.fixture
def admin_translator_list_url():
    return reverse("admin-translator-list")


@pytest.fixture
def admin_translator_detail_url():
    def url(translator_id):
        return reverse("admin-translator-detail", kwargs={"pk": translator_id})

    return url


@pytest.fixture
def admin_publisher_list_url():
    return reverse("admin-publisher-list")


@pytest.fixture
def admin_publisher_detail_url():
    def url(publisher_id):
        return reverse("admin-publisher-detail", kwargs={"pk": publisher_id})

    return url


@pytest.fixture
def admin_category_list_url():
    return reverse("admin-category-list")


@pytest.fixture
def admin_category_detail_url():
    def url(category_id):
        return reverse("admin-category-detail", kwargs={"pk": category_id})

    return url


@pytest.fixture
def admin_language_list_url():
    return reverse("admin-language-list")


@pytest.fixture
def admin_language_detail_url():
    def url(language_id):
        return reverse("admin-language-detail", kwargs={"pk": language_id})

    return url


@pytest.fixture
def admin_book_list_url():
    return reverse("admin-book-list")


@pytest.fixture
def admin_book_detail_url():
    def url(book_id):
        return reverse("admin-book-detail", kwargs={"pk": book_id})

    return url


@pytest.fixture
def admin_comment_list_url():
    return reverse("admin-comment-list")


@pytest.fixture
def admin_comment_detail_url():
    def url(comment_id):
        return reverse("admin-comment-detail", kwargs={"pk": comment_id})

    return url
