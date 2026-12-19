from apps.carts.api.v1.public.views.cart_item_viewset import CartItemViewSet
from apps.carts.api.v1.public.views.cart_viewset import CartViewSet
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers

router = DefaultRouter()
router.register("carts", CartViewSet, basename="public-cart")

# ------------------- Create Nested Routers ↓ -------------------
cart_item_router = routers.NestedDefaultRouter(router, "carts", lookup="cart")
cart_item_router.register("items", CartItemViewSet, basename="cart-item")

urlpatterns = [
    path("", include(router.urls)),
    path("", include(cart_item_router.urls)),
]
