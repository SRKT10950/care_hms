import os
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from django.db import connection, transaction

class Command(BaseCommand):
    help = "Initialize the first administrator from environment credentials."

    @transaction.atomic
    def handle(self, *args, **options):
        email = os.environ.get("BOOTSTRAP_ADMIN_EMAIL", "").strip().lower()
        password = os.environ.get("BOOTSTRAP_ADMIN_PASSWORD")
        if not email or not password:
            raise CommandError("Bootstrap credentials are required.")
        with connection.cursor() as cursor:
            cursor.execute("SELECT pg_advisory_xact_lock(%s)", [71403211])
        User = get_user_model()
        existing = User.objects.filter(email__iexact=email).first()
        if existing:
            if existing.role != "ADMIN" or not existing.is_active:
                raise CommandError("Existing account is not an active administrator.")
            self.stdout.write("Administrator already exists.")
            return
        if User.objects.filter(role="ADMIN").exists():
            raise CommandError("An administrator already exists.")
        User.objects.create_user(email=email, password=password, role="ADMIN", is_staff=True)
        self.stdout.write(self.style.SUCCESS("Administrator initialized."))
