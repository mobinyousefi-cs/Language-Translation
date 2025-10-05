#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Language Translator (Tkinter + CLI)
File: utils.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Utility helpers: language tables, normalization, safe lookups.
"""

from __future__ import annotations
from typing import Dict

try:
    # googletrans exposes LANGUAGES as {code: name}
    from googletrans import LANGUAGES as GT_LANGUAGES
except Exception:
    GT_LANGUAGES = {}

# Fallback minimal language map if googletrans is not present during tooling.
_FALLBACK_LANGUAGES: Dict[str, str] = {
    "auto": "detect",
    "en": "english",
    "fa": "persian",
    "fr": "french",
    "de": "german",
    "es": "spanish",
    "it": "italian",
}

def language_map() -> Dict[str, str]:
    """Return normalized language map {code: title-cased name} including 'auto'."""
    table = {"auto": "Detect"}
    source = GT_LANGUAGES or _FALLBACK_LANGUAGES
    for code, name in source.items():
        table[code.lower()] = name.title()
    return table

def normalize_lang_code(code: str) -> str:
    """Return a normalized BCP-47-ish lower-case language code (e.g., 'EN' -> 'en')."""
    if not code:
        return "auto"
    return code.strip().lower()
