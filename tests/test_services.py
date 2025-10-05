# -*- coding: utf-8 -*-
"""
Basic unit tests for service wrapper. Network calls are mocked to keep tests deterministic.
"""

from __future__ import annotations
import types
import pytest

from langtranslator.services import TranslationService, TranslationResult


class DummyGT:
    def __init__(self, *_, **__):
        pass

    class _R:
        def __init__(self, text, src):
            self.text = text
            self.src = src

    def translate(self, text, src, dest):
        # Fake behavior: prepend code to prove transformation and echo src->dest
        return self._R(text=f"[{dest}] {text}", src=src if src != "auto" else "en")


def test_translate_mocked(monkeypatch):
    # Patch googletrans translator inside module
    import langtranslator.services as svcmod

    monkeypatch.setattr(svcmod, "GoogleTranslator", DummyGT, raising=True)

    svc = TranslationService()
    out: TranslationResult = svc.translate("Hello world", src="auto", dest="fa")
    assert out.text.startswith("[fa] ")
    assert out.dest == "fa"
    assert out.src in {"en", "auto"}  # mocked detect sets to 'en' when auto
