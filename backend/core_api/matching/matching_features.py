from rapidfuzz import fuzz
from rapidfuzz.distance import JaroWinkler
from backend.core_api.matching import normalise
from backend.core_api.models import Race, Result
from .normalise import normalise
import math

# returns similarity features between the race and the result
def get_matching_features(race: Race, result: Result):
    # normalise titles
    race_title_normal = normalise(race.title)
    result_title_normal = normalise(result.title)

    # days difference
    days_diff = abs((race.date_ran - result.date_ran).days)

    # do distance later
    dist_score = None
    if race.distance and result.distance:
        pass

    loc_score = None
    if race.location and result.location:
        loc_score = 1.0 if fuzz.partial_ratio(race.location, result.location) > 85 else 0.0

    return {
        "title_token_set": fuzz.token_set_ratio(race_title_normal, result_title_normal) / 100.0,
        "title_jaro_winkler": JaroWinkler.normalized_similarity(race_title_normal, result_title_normal),
        "date_proximity": math.exp(-days_diff / 2.0),
        "distance_score": dist_score,
        "location_score": loc_score
    }

