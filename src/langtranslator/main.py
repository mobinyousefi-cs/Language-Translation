#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Language Translator (Tkinter + CLI)
File: main.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
CLI + launcher. If called with arguments, runs a CLI translation.
If called without, launches the Tkinter GUI.
"""

from __future__ import annotations
import argparse
import sys

from .services import TranslationService
from .gui import run_app
from . import __version__


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="langtranslator",
        description="Language Translator (Tkinter GUI + CLI) — powered by googletrans & textblob.",
    )
    p.add_argument("--text", type=str, help="Text to translate (if provided, runs in CLI mode).")
    p.add_argument("--src", type=str, default="auto", help="Source language code (default: auto).")
    p.add_argument("--dest", type=str, default="en", help="Target language code (default: en).")
    p.add_argument("--version", action="store_true", help="Print version and exit.")
    return p


def cli_main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.version:
        print(__version__)
        return 0

    if not args.text:
        # No CLI text -> run GUI
        run_app()
        return 0

    svc = TranslationService()
    res = svc.translate(args.text, src=args.src, dest=args.dest)
    print(res.text)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(cli_main(sys.argv[1:]))
