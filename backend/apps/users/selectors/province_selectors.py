from apps.users.models import City, Province


def get_public_province_queryset():
    return Province.objects.only("id", "name").order_by("name")


def get_cities_by_province_queryset(province_id: int):
    return City.objects.filter(province_id=province_id).only("id", "name").order_by("name")


def get_admin_province_queryset():
    return Province.objects.all().order_by("-modified_at")
