from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db.models import Q

class Race(models.Model):
    created = models.DateTimeField(auto_now_add=True)

    # data fields
    title = models.CharField(max_length=100, blank=True, default="")
    date_ran = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=200, blank=True, default="")
    distance = models.CharField(max_length=100, blank=True, default="")

    # calendar source fields
    source = models.CharField(max_length=100)
    source_id = models.CharField(max_length=100, blank=True, default="")
    source_url = models.URLField(blank=True, default="")

    # no 2 races should have the same source and ID
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["source", "source_id"], name="unique_race_per_source")
        ]


class Result(models.Model):
    created = models.DateTimeField(auto_now_add=True)

    # source fields
    source = models.CharField(max_length=100, blank=True, default="")
    source_url = models.URLField()

    # raw scraped
    title = models.CharField(max_length=200, blank=True, default="")
    date_ran = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=100, blank=True, default="")
    distance = models.CharField(max_length=100, blank=True, default="")


class Match(models.Model):
    created = models.DateTimeField(auto_now_add=True)

    # foreign key connections
    race = models.ForeignKey(Race, on_delete=models.CASCADE, related_name="match", null=True, blank=True)
    result = models.ForeignKey(Result, on_delete=models.CASCADE, related_name="match", null=True, blank=True)

    # for manual admin decisions
    score = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(1.0)]
    )
    score_explanation = models.CharField(max_length=100, blank=True, default="")

    class Status(models.TextChoices):
        PROPOSED = "proposed"
        CONFIRMED = "confirmed"
        REJECTED = "rejected"

    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PROPOSED)
    decided_by = models.ForeignKey("auth.User", null=True, blank=True, on_delete=models.SET_NULL)
    decided_at = models.DateField(null=True, blank=True)

    # CONSTRAINTS:
    # no 2 matches may connect same result to same race
    # score MUST be between 0 and 1
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["race", "result"], name="unique_match_pair"),
            models.CheckConstraint(
                condition=Q(score__gte=0.0) & Q(score__lte=1.0),
                name="match_score_between_0_and_1",
            ),
        ]