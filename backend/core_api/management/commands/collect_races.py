import time

from django.core.management.base import BaseCommand
from core_api.collectors.calendar.athletics_ireland import AthleticsIrelandCollector
from core_api.models import Race
from core_api.collectors import parsing

class Command(BaseCommand):
    

    help = "Collect races from Athletics Ireland and store to DB" # HARD CODED

    def handle(self, *args, **options):
        start = time.time()

        collectors = [
            AthleticsIrelandCollector()
        ]
        races = []
        for c in collectors:
            races += c.fetch_parse_data()

        self.stdout.write(f"processed {len(races)} races. Saving...")

        created_count = 0
        updated_count = 0

        # convert json to model objects
        for r in races:
            _, created = Race.objects.update_or_create(
                source=r["source"],
                source_id=r["source_id"],
                defaults={
                    "title": r["title"],
                    "date_ran": parsing.parse_date(r["date_ran"]),
                    "location": r["location"],
                    "distance": r["distance"],
                    "source_url": r["source_url"],
                },
            )

            if created:
                created_count += 1
            else:
                updated_count += 1

        end = time.time()

        # output success result
        self.stdout.write(f"{created_count} races saved, {updated_count} races updated. Took {round(end - start, 2)} seconds.")