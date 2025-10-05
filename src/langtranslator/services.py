#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Language Translator (Tkinter + CLI)
File: services.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Translation and language-detection services wrapped in a clean API.
Uses:
- googletrans for translation
- textblob for language detection fallback
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

from .utils import normalize_lang_code

# Lazy imports so the CLI can print friendly errors if missing
try:
    from googletrans import Translator as GoogleTranslator
except Exception:  # pragma: no cover
    GoogleTranslator = None  # type: ignore

try:
    from textblob import TextBlob
except Exception:  # pragma: no cover
    TextBlob = None  # type: ignore


@dataclass
class TranslationResult:
    text: str
    src: str
    dest: str
    detected_src: Optional[str] = None


class TranslationService:
    """A thin abstraction over googletrans + textblob."""

    def __init__(self) -> None:
        if GoogleTranslator is None:
            raise RuntimeError(
                "googletrans is not installed or failed to import. "
                "Install with: pip install googletrans==4.0.0rc1"
            )
        self._translator = GoogleTranslator(service_urls=("translate.googleapis.com",))

    def detect_language(self, text: str) -> Optional[str]:
        """Detect language using TextBlob if available; otherwise let googletrans detect during translate."""
        if not text.strip():
            return None
        if TextBlob is not None:
            try:
                return str(TextBlob(text).detect_language())
            except Exception:
                return None
        return None

    def translate(self, text: str, src: str = "auto", dest: str = "en") -> TranslationResult:
        """Translate text from src to dest. If src=='auto', detection is automatic."""
        if not text.strip():
            return TranslationResult(text="", src=normalize_lang_code(src), dest=normalize_lang_code(dest))

        src_n = normalize_lang_code(src)
        dest_n = normalize_lang_code(dest)

        detected = None
        if src_n == "auto":
            detected = self.detect_language(text)

        try:
            result = self._translator.translate(text, src=src_n, dest=dest_n)
            # googletrans returns .src which may be detected code
            final_src = result.src or src_n
            return TranslationResult(text=result.text, src=final_src, dest=dest_n, detected_src=detected or final_src)
        except Exception as exc:
            # Provide a helpful error with context
            raise RuntimeError(f"Translation failed (src='{src_n}', dest='{dest_n}'): {exc}") from exc
