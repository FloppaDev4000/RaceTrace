from core_api.models import Race, Result, Match
from django.core.management.base import BaseCommand

class Command(BaseCommand):

    help = "Remove data from tables Race, Result and Match"

    def handle(self, *args, **options):
        races_deleted = Race.objects.all().delete()
        print(f"Deleted {races_deleted} races")

        results_deleted = Result.objects.all().delete()
        print(f"Deleted {results_deleted} results")

        matches_deleted = Match.objects.all().delete()
        print(f"Deleted {matches_deleted} matches")
