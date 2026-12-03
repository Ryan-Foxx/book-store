from apps.users.models import City


def get_admin_city_list_queryset():
    return (
        City.objects.select_related("province")
        .only(
            "id",
            "province__name",
            "name",
            "created_at",
            "modified_at",
        )
        .order_by("-modified_at")
    )


def get_admin_city_detail_queryset():
    return City.objects.select_related("province").only(
        "id",
        "province__name",
        "name",
        "created_at",
        "modified_at",
    )


def get_admin_city_base_queryset():
    return City.objects.all()
