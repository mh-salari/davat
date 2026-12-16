"""Tests for normalize_letters(), and for the letters normalize_persian() and clean() write."""

import unicodedata

import pytest

from davat import clean, normalize_letters, normalize_persian

ZWNJ = "\u200c"

# The Unicode blocks of shaped letters, without the dots and signs between them.
SHAPED_RANGES = ((0xFB50, 0xFBB1), (0xFBD3, 0xFBFF), (0xFE80, 0xFEFC))
SHAPED_LETTERS = [
    chr(code) for start, end in SHAPED_RANGES for code in range(start, end + 1) if unicodedata.name(chr(code), "")
]


# --- Letters written with another code ---


def test_arabic_yeh_and_kaf():
    assert normalize_letters("كتاب عربي") == "کتاب عربی"


def test_alef_maksura():
    assert normalize_letters("مصطفى") == "مصطفی"


def test_urdu_heh_and_yeh():
    assert normalize_letters("ہمہ ے") == "همه ی"


def test_noon_ghunna_is_noon():
    assert normalize_letters("جہاں") == "جهان"


# --- Shaped forms ---


@pytest.mark.parametrize(
    ("shapes", "letter"),
    [
        ("ﺍﺎ", "ا"),
        ("ﺁﺂ", "آ"),
        ("ﺏﺐﺑﺒ", "ب"),
        ("ﭖﭗﭘﭙ", "پ"),
        ("ﺝﺞﺟﺠ", "ج"),
        ("ﭺﭻﭼﭽ", "چ"),
        ("ﮊﮋ", "ژ"),
        ("ﻉﻊﻋﻌ", "ع"),
        ("ﻕﻖﻗﻘ", "ق"),
        ("ﻙﻚﻛﻜ", "ک"),
        ("ﻝﻞﻟﻠ", "ل"),
        ("ﻥﻦﻧﻨ", "ن"),
        ("ﯼﯽﯾﯿ", "ی"),
        ("ﺉﺊﺋﺌ", "ئ"),
    ],
)
def test_every_shape_of_a_letter_is_the_letter(shapes: str, letter: str):
    assert normalize_letters(shapes) == letter * len(shapes)


def test_lam_alef_is_two_letters():
    assert normalize_letters("ﻻﻼ") == "لالا"


@pytest.mark.parametrize("shaped", SHAPED_LETTERS)
def test_no_shaped_letter_is_left(shaped: str):
    assert not set(normalize_letters(shaped)) & set(SHAPED_LETTERS)


def test_a_line_typed_in_shaped_forms():
    assert normalize_letters("ﺑﺎ ﺑﺪاﻧﺪﻳﺶ هم ﻧﻜﻮﻳﻰ کن") == "با بداندیش هم نکویی کن"


# --- What stays as it is ---


@pytest.mark.parametrize(
    "text",
    [
        "مِنّت خدای را عَزَّ وَ جَلَّ",
        f"بی{ZWNJ}گمان به{ZWNJ}صورت می{ZWNJ}رود",
        "که گر  باز آید ؟",
        "سؤال تأمل جزء رحمة خانهٔ خانۀ",
        'he said "12.5", and left',
        "",
    ],
)
def test_everything_else_stays(text: str):
    assert normalize_letters(text) == text


# --- The same letters in normalize_persian() and clean() ---


def test_normalize_persian_reads_shaped_forms():
    assert normalize_persian("ﺑﺪاﻧﺪﻳﺶ") == "بداندیش"


def test_hamza_is_kept():
    assert normalize_persian("جزء") == "جزء"
    assert clean("جزء") == "جزء"
