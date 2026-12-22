from django.contrib import admin

from .models import Race, Result

# register data models with relevant fields on admin view
@admin.register(Race)
class RaceAdmin(admin.ModelAdmin):
    list_display = ("title", "date_ran", "location", "distance", "source")
    search_fields = ("title", "location")
    list_filter = ("source", "date_ran")
    
@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ("title", "date_ran", "distance", "source")
    search_fields = ("title", "source")
    list_filter = ["source"]