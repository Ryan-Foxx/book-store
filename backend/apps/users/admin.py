from apps.users.forms.address_forms import AddressAdminForm
from apps.users.services.address_services import create_address
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Address, City, Province, User, UserProfile

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin for the User model.

    Role is the source of truth for permission flags, so `is_staff`
    and `is_superuser` are displayed as read-only fields.
    """

    model = User

    list_display = (
        "id",
        "username",
        "email",
        "phone_number",
        "role",
        "is_staff",
        "is_superuser",
        "is_active",
        "date_joined",
    )

    list_filter = (
        "role",
        "is_active",
        "is_staff",
        "is_superuser",
        "date_joined",
    )

    search_fields = (
        "username",
        "email",
        "phone_number",
        "first_name",
        "last_name",
    )

    readonly_fields = (
        "last_login",
        "date_joined",
        "is_staff",
        "is_superuser",
    )

    ordering = ("-date_joined",)

    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        (None, {"fields": ("email", "first_name", "last_name", "phone_number", "role")}),
    )

    fieldsets = BaseUserAdmin.fieldsets + ((None, {"fields": ("phone_number", "role")}),)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    model = UserProfile
    list_display = (
        "id",
        "user",
        "avatar",
        "created_at",
        "modified_at",
    )

    list_filter = (
        "created_at",
        "modified_at",
    )

    list_per_page = 10
    # Fixed: Query across User relations rather than referencing the relation directly
    search_fields = (
        "user__username",
        "user__email",
        "user__phone_number",
        "user__first_name",
        "user__last_name",
    )
    ordering = ("-created_at",)


@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    model = Province

    list_display = (
        "id",
        "name",
        "created_at",
        "modified_at",
    )

    list_filter = (
        "created_at",
        "modified_at",
    )

    list_per_page = 10
    search_fields = ("name",)
    ordering = ("-created_at",)


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    model = City

    list_display = (
        "id",
        "province",
        "name",
        "created_at",
        "modified_at",
    )

    list_filter = (
        "created_at",
        "modified_at",
    )

    list_per_page = 10
    search_fields = (
        "province__name",
        "name",
    )
    ordering = ("-created_at",)


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    model = Address
    form = AddressAdminForm

    # --- Display & Layout Options ---
    list_display = (
        "id",
        "user",
        "city",
        "postal_code",
        "address_line",
        "title",
        "recipient_name",
        "recipient_phone",
        "created_at",
        "modified_at",
    )

    list_filter = (
        "created_at",
        "modified_at",
        "city__province",
    )

    search_fields = (
        "user__username",
        "city__name",
        "city__province__name",
        "postal_code",
        "recipient_name",
        "recipient_phone",
    )

    ordering = ("-created_at",)
    list_per_page = 10

    # Prevent N+1 queries in admin changelist
    list_select_related = ("user", "city__province")

    # --- Overrides ---
    def save_model(self, request, obj, form, change):
        if change:
            obj.full_clean()
            obj.save()
            return

        created_address = create_address(
            user=obj.user,
            city=obj.city,
            postal_code=obj.postal_code,
            address_line=obj.address_line,
            title=obj.title,
            recipient_name=obj.recipient_name,
            recipient_phone=obj.recipient_phone,
        )

        obj.pk = created_address.pk
        obj._state.adding = False
