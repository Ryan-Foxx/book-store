from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import UserManager
from .utils.paths import user_profile_avatar_upload_path
from .validators import (
    iran_postal_code_validator,
    normalize_ir_mobile,
    validate_iranian_mobile,
)


class User(AbstractUser):
    ROLE_CHOICE_OWNER = "owner"
    ROLE_CHOICE_ADMIN = "admin"
    ROLE_CHOICE_CUSTOMER = "customer"

    ROLE_CHOICES = [
        (ROLE_CHOICE_OWNER, "Owner"),
        (ROLE_CHOICE_ADMIN, "Admin"),
        (ROLE_CHOICE_CUSTOMER, "Customer"),
    ]

    email = models.EmailField(max_length=254, verbose_name="email address", unique=True)
    phone_number = models.CharField(max_length=15, unique=True, validators=[validate_iranian_mobile])
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_CHOICE_CUSTOMER)

    # Authentication still uses the username field
    USERNAME_FIELD = "username"

    # Required fields when creating a superuser via createsuperuser
    REQUIRED_FIELDS = ["email", "phone_number"]

    def clean(self):
        super().clean()

        if self.email:
            self.email = self.email.strip().lower()

        # Normalize phone number before validation/storage
        if self.phone_number:
            self.phone_number = normalize_ir_mobile(self.phone_number)

        # Ensure permission flags stay consistent with the role
        self._sync_role_permissions()

    def _sync_role_permissions(self):
        """
        Synchronize role with is_staff and is_superuser.

        In this model, `role` is the single source of truth.
        Permission flags are always derived from the role to avoid
        inconsistent states.

        Rules:
        - owner    -> is_superuser=True,  is_staff=True
        - admin    -> is_superuser=False, is_staff=True
        - customer -> is_superuser=False, is_staff=False
        """

        if self.role == self.ROLE_CHOICE_OWNER:
            self.is_superuser = True
            self.is_staff = True
        elif self.role == self.ROLE_CHOICE_ADMIN:
            self.is_superuser = False
            self.is_staff = True
        else:  # customer
            self.is_superuser = False
            self.is_staff = False

    def save(self, *args, **kwargs):
        """
        Ensure normalization, role-permission synchronization, and model validation
        are applied before saving, even when update_fields is explicitly passed.
        """

        if self.phone_number:
            self.phone_number = normalize_ir_mobile(self.phone_number)

        self._sync_role_permissions()
        self.full_clean()

        # Ensure derived security flags are saved when updating role via update_fields
        update_fields = kwargs.get("update_fields")
        if update_fields is not None:
            update_fields = set(update_fields)
            if "role" in update_fields:
                update_fields.update({"is_staff", "is_superuser"})
            kwargs["update_fields"] = update_fields

        super().save(*args, **kwargs)

    objects = UserManager()

    def __str__(self):
        return f"{self.username} ({self.role})"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    avatar = models.ImageField(upload_to=user_profile_avatar_upload_path, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user} Profile"


class Province(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "province"
        verbose_name_plural = "provinces"

    def __str__(self):
        return self.name


class City(models.Model):
    province = models.ForeignKey(Province, on_delete=models.PROTECT, related_name="cities")
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["province", "name"], name="unique_users_city_province_name")]
        verbose_name = "city"
        verbose_name_plural = "cities"

    def __str__(self):
        return f"{self.name}, {self.province.name}"

MAX_ADDRESSES_PER_USER = 3
class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="addresses")
    city = models.ForeignKey(City, on_delete=models.PROTECT, related_name="addresses")
    postal_code = models.CharField(max_length=10, validators=[iran_postal_code_validator])
    address_line = models.CharField(max_length=500)
    title = models.CharField(max_length=100, blank=True)
    recipient_name = models.CharField(max_length=150, blank=True)
    recipient_phone = models.CharField(max_length=15, validators=[validate_iranian_mobile], blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "address"
        verbose_name_plural = "addresses"

    def __str__(self):
        return self.title or f"{self.user} — {self.city}"
