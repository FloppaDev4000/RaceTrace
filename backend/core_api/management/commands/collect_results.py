#popupraces version

import time

from django.core.management.base import BaseCommand
from core_api.collectors.result.just_run_events import JustRunEventsCollector
from core_api.collectors.result.popup_races import PopupRacesCollector
from core_api.models import Result
import dateparser

class Command(BaseCommand):

    help = "Collect results from all results sources and store to DB"

    def handle(self, *args, **options):
        start = time.time()

        collectors = [
            PopupRacesCollector(),
            JustRunEventsCollector()
        ]
        results = []
        for c in collectors:
            results += c.fetch_parse_data()

        self.stdout.write(f"processed {len(results)} results. Saving...")

        created_count = 0
        updated_count = 0

        # convert json to model objects
        for r in results:
            _, created = Result.objects.update_or_create(
                source=r["source"],
                title=r["title"],
                source_url=r["source_url"],
                defaults={
                    "date_ran": dateparser.parse(r["date_ran"]) if r["date_ran"] else None,
                    "distance": r["distance"]
                }
            )

            if created:
                created_count += 1
            else:
                updated_count += 1

        end = time.time()
        # output success result
        self.stdout.write(f"{created_count} results saved, {updated_count} results updated. Took {round(end - start, 2)} seconds.")