import re
import unicodedata

PHRASE_SYNONYMS = {
    "half marathon": "halfmarathon",
    "cross country": "crosscountry",
    "athletics club": "ac",
    "athletic club": "ac",
    "track and field": "trackfield",
    "road race": "race",
}

WORD_SYNONYMS = {
    "hm": "halfmarathon",
    "xc": "crosscountry",
    "st": "saint",
    "co": "county",
    "mt": "mount",
    "kms": "km",
    "kilometers": "km",
    "kilometres": "km",
}

# normalize common title elements for simple matching
def normalise(title: str):

    # replace fadas with ascii letters
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()

    # set to lower case
    t = t.lower()

    # strip any years from title (year will be stored in date anyway)
    t = re.sub(r"\b(19|20|21)\d{2}\b", " ", t)

    # remove apostrophes
    t = re.sub(r"['’‘]", "", t)

    # replace other punctuation with whitespace
    t = re.sub(r"[^a-z0-9 ]", " ", t)

    # replace common synonyms and split to words
    for phrase, replacement in PHRASE_SYNONYMS.items():
        t = t.replace(phrase, replacement)
    words = [WORD_SYNONYMS.get(w, w) for w in t.split()]

    # remove extra whitespace
    return " ".join(words)
