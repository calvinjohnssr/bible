#!/usr/bin/env python3
"""search_lib.py — shared D-20 search logic (Cross-Walk 024).

The normalisation and Bible-reference recognition used by
build_search_index.py (index-time) and by tests/search_fixtures.py
(known-answer fixtures). The reader-facing page runs the mirror
implementation in site/search.js; the Node harness
(tests/search_harness.js) holds the SAME known answers against the
JavaScript, so the two implementations cannot drift silently.

Normalisation (CG-D03): Unicode NFD, combining marks stripped (Greek
accents/breathings and Hebrew vowel points are Mn-class marks, so one
rule serves both), case folded, final sigma folded to sigma,
punctuation folded to spaces. Matching works on the stripped form;
display always uses the original text — normalisation affects
discovery, never the scholarly text itself (CG-D03's own fence).

Reference recognition (CG-D04): a small explicit book table — the
books this project's record actually cites — mapping every filed
abbreviation to one canonical book key, so "Jn 1:1" (John's Gospel)
and "1 Jn 5:7" / "I John 5:7" (the First Epistle) can never conflate.
"""
import re
import unicodedata

# canonical key -> (display name, [abbreviations, longest first])
BOOKS = {
    "gen": ("Genesis", ["genesis", "gen", "gn"]),
    "exod": ("Exodus", ["exodus", "exod", "ex"]),
    "lev": ("Leviticus", ["leviticus", "lev"]),
    "num": ("Numbers", ["numbers", "num", "nm"]),
    "deut": ("Deuteronomy", ["deuteronomy", "deut", "dt"]),
    "josh": ("Joshua", ["joshua", "josh", "jos"]),
    "judg": ("Judges", ["judges", "judg", "jdg"]),
    "sam1": ("1 Samuel", ["1 samuel", "1 sam", "1samuel", "i samuel"]),
    "sam2": ("2 Samuel", ["2 samuel", "2 sam", "2samuel", "ii samuel"]),
    "kgs1": ("1 Kings", ["1 kings", "1 kgs", "i kings"]),
    "kgs2": ("2 Kings", ["2 kings", "2 kgs", "ii kings"]),
    "isa": ("Isaiah", ["isaiah", "isa", "is"]),
    "jer": ("Jeremiah", ["jeremiah", "jer"]),
    "ezek": ("Ezekiel", ["ezekiel", "ezek", "ez"]),
    "dan": ("Daniel", ["daniel", "dan", "dn"]),
    "ps": ("Psalms", ["psalms", "psalm", "ps", "pss"]),
    "prov": ("Proverbs", ["proverbs", "prov", "pr"]),
    "eccl": ("Ecclesiastes", ["ecclesiastes", "eccl", "ec"]),
    "matt": ("Matthew", ["matthew", "matt", "mt"]),
    "mark": ("Mark", ["mark", "mk"]),
    "luke": ("Luke", ["luke", "lk", "luc"]),
    "john": ("John", ["john", "jn", "jno"]),
    "acts": ("Acts", ["acts", "ac"]),
    "rom": ("Romans", ["romans", "rom", "ro"]),
    "cor1": ("1 Corinthians", ["1 corinthians", "1 cor", "1corinthians", "i corinthians"]),
    "cor2": ("2 Corinthians", ["2 corinthians", "2 cor", "2corinthians", "ii corinthians"]),
    "gal": ("Galatians", ["galatians", "gal"]),
    "eph": ("Ephesians", ["ephesians", "eph"]),
    "phil": ("Philippians", ["philippians", "phil"]),
    "col": ("Colossians", ["colossians", "col"]),
    "thess1": ("1 Thessalonians", ["1 thessalonians", "1 thess", "i thessalonians"]),
    "thess2": ("2 Thessalonians", ["2 thessalonians", "2 thess", "ii thessalonians"]),
    "tim1": ("1 Timothy", ["1 timothy", "1 tim", "i timothy"]),
    "tim2": ("2 Timothy", ["2 timothy", "2 tim", "ii timothy"]),
    "titus": ("Titus", ["titus", "tit"]),
    "hebr": ("Hebrews", ["hebrews", "hebr", "heb"]),
    "jas": ("James", ["james", "jas"]),
    "pet1": ("1 Peter", ["1 peter", "1 pet", "1peter", "i peter"]),
    "pet2": ("2 Peter", ["2 peter", "2 pet", "2peter", "ii peter"]),
    "john1": ("1 John", ["1 john", "1 jn", "1john", "1jn", "i john", "i jn"]),
    "john2": ("2 John", ["2 john", "2 jn", "2john", "2jn", "ii john", "ii jn"]),
    "john3": ("3 John", ["3 john", "3 jn", "3john", "3jn", "iii john", "iii jn"]),
    "jude": ("Jude", ["jude"]),
    "rev": ("Revelation", ["revelation", "rev", "apocalypse"]),
}

_ABBR_TO_KEY = {}
for _key, (_disp, _abbrs) in BOOKS.items():
    for _a in _abbrs:
        _ABBR_TO_KEY[_a] = _key

# Longest-abbreviation-first alternation so "1 john" wins over "john".
_ABBR_ALT = "|".join(re.escape(a) for a in
                     sorted(_ABBR_TO_KEY, key=len, reverse=True))
REF_RE = re.compile(
    r"\b(" + _ABBR_ALT + r")\.?\s+(\d{1,3})\s*[:.]\s*(\d{1,3})"
    r"(?:\s*[-–]\s*(\d{1,3}))?",
    re.IGNORECASE)


def strip_marks(s):
    """NFD, drop combining marks (accents, breathings, niqqud), recompose."""
    decomposed = unicodedata.normalize("NFD", s)
    kept = [c for c in decomposed if unicodedata.category(c) != "Mn"]
    return unicodedata.normalize("NFC", "".join(kept))


def normalize(s):
    """The matching form: marks stripped, case folded, punctuation -> space."""
    s = strip_marks(s).lower().replace("ς", "σ")
    s = "".join(c if (c.isalnum() or c.isspace()) else " " for c in s)
    return " ".join(s.split())


def tokens(s):
    return normalize(s).split()


def parse_references(text):
    """All Bible references in *text*, as canonical 'book chapter:verse'
    keys (verse ranges expand to their end verse as a second key)."""
    found = []
    for m in REF_RE.finditer(text):
        key = _ABBR_TO_KEY.get(m.group(1).lower().rstrip("."))
        if key is None:
            continue
        ref = f"{key} {int(m.group(2))}:{int(m.group(3))}"
        if ref not in found:
            found.append(ref)
        if m.group(4):
            end = f"{key} {int(m.group(2))}:{int(m.group(4))}"
            if end not in found:
                found.append(end)
    return found


def parse_query_reference(query):
    """If the whole query is (or starts with) one Bible reference,
    return its canonical key; else None."""
    refs = parse_references(query.strip())
    return refs[0] if refs else None


def ref_display(ref_key):
    book, rest = ref_key.split(" ", 1)
    return f"{BOOKS[book][0]} {rest}"
