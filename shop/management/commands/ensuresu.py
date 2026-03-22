"""
Management command per creare superuser automaticamente su Render
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = 'Crea superuser se non esiste (per deploy automatico)'

    def handle(self, *args, **options):
        User = get_user_model()
        
        username = 'admin'
        email = 'admin@cuorezampa.it'
        password = 'Admin2026!'
        
        if not User.objects.filter(username=username).exists():
            User.objects.create_superuser(
                username=username,
                email=email,
                password=password
            )
            self.stdout.write(
                self.style.SUCCESS(f'✅ Superuser "{username}" creato con successo!')
            )
            self.stdout.write(
                self.style.WARNING(f'⚠️  RICORDA DI CAMBIARE LA PASSWORD DOPO IL PRIMO LOGIN!')
            )
        else:
            self.stdout.write(
                self.style.WARNING(f'⚠️  Superuser "{username}" esiste già')
            )
