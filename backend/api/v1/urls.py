from django.urls import include, path

urlpatterns = [
    # Public Routes
    path("", include("apps.users.api.v1.urls")),
    path("public/", include("apps.users.api.v1.public.urls")),
    path("public/", include("apps.books.api.v1.public.urls")),
    path("public/", include("apps.carts.api.v1.public.urls")),

    # Admin Routes
    path("admin/", include("apps.books.api.v1.admin.urls")),
    path("admin/", include("apps.users.api.v1.admin.urls")),
]
