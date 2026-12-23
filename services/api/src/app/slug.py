"""Metinden URL'de kullanılabilir ASCII slug üreten yardımcı."""
from __future__ import annotations

import re

_TR_MAP = str.maketrans({
    "İ": "i", "I": "i", "ı": "i",
    "Ç": "c", "ç": "c",
    "Ğ": "g", "ğ": "g",
    "Ö": "o", "ö": "o",
    "Ş": "s", "ş": "s",
    "Ü": "u", "ü": "u",
})

_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """Küçük harfli, ASCII slug döndürür; sonuç boş olabilir."""
    ascii_text = text.translate(_TR_MAP).lower()
    return _NON_ALNUM.sub("-", ascii_text).strip("-")
