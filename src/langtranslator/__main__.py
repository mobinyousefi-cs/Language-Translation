#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Language Translator (Tkinter + CLI)
File: __main__.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Module entrypoint. Enables `python -m langtranslator` and installed console script.
"""

from .main import cli_main

if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(cli_main())
