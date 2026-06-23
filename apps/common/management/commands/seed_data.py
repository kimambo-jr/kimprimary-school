from django.core.management.base import BaseCommand
from scripts.seed_data import run

class Command(BaseCommand):
    help = 'Seed the database with initial data'

    def handle(self, *args, **options):
        run()
