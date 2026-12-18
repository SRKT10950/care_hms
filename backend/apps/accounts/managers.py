from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.password_validation import validate_password
from django.db import transaction

class UserManager(BaseUserManager):
    use_in_migrations = True

    @transaction.atomic
    def create_user(self, email, password=None, **fields):
        if not email or not password or not fields.get("role"):
            raise ValueError("Email, password and role are required.")
        user = self.model(email=self.normalize_email(email).lower(), **fields)
        validate_password(password, user)
        user.set_password(password)
        user.full_clean()
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **fields):
        fields.update(role="ADMIN", is_staff=True, is_superuser=True)
        return self.create_user(email, password, **fields)
