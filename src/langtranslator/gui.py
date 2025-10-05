#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Language Translator (Tkinter + CLI)
File: gui.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Tkinter GUI for the language translator app.
"""

from __future__ import annotations
import tkinter as tk
from tkinter import ttk, messagebox

from .services import TranslationService
from .utils import language_map, normalize_lang_code


class TranslatorApp(ttk.Frame):
    """A clean Tkinter application for language translation."""

    def __init__(self, master: tk.Tk | tk.Toplevel | None = None) -> None:
        self.root = master or tk.Tk()
        super().__init__(self.root, padding=12)
        self.root.title("Language Translator — Mobin Yousefi")
        self.root.geometry("900x520")
        self.root.minsize(800, 480)

        self.service = TranslationService()
        self.langs = language_map()

        self._build_widgets()

    def _build_widgets(self) -> None:
        # Top controls (language dropdowns + translate button)
        topbar = ttk.Frame(self)
        topbar.pack(fill="x", pady=(0, 8))

        ttk.Label(topbar, text="Source:").pack(side="left", padx=(0, 4))
        self.src_var = tk.StringVar(value="auto")
        self.src_combo = ttk.Combobox(
            topbar,
            textvariable=self.src_var,
            values=[f"{code} — {name}" for code, name in self.langs.items()],
            state="readonly",
            width=28,
        )
        self.src_combo.pack(side="left", padx=(0, 12))

        ttk.Label(topbar, text="Target:").pack(side="left", padx=(0, 4))
        self.dest_var = tk.StringVar(value="en")
        self.dest_combo = ttk.Combobox(
            topbar,
            textvariable=self.dest_var,
            values=[f"{code} — {name}" for code, name in self.langs.items() if code != "auto"],
            state="readonly",
            width=28,
        )
        self.dest_combo.pack(side="left", padx=(0, 12))

        self.translate_btn = ttk.Button(topbar, text="Translate", command=self._on_translate)
        self.translate_btn.pack(side="left")

        # Main text areas
        body = ttk.PanedWindow(self, orient="horizontal")
        body.pack(fill="both", expand=True)

        left = ttk.Frame(body)
        right = ttk.Frame(body)
        body.add(left, weight=1)
        body.add(right, weight=1)

        ttk.Label(left, text="Input Text").pack(anchor="w")
        self.input_text = tk.Text(left, wrap="word", height=18)
        self.input_text.pack(fill="both", expand=True, pady=(4, 0))

        toolbar = ttk.Frame(left)
        toolbar.pack(fill="x", pady=6)
        ttk.Button(toolbar, text="Clear", command=lambda: self.input_text.delete("1.0", "end")).pack(side="left")

        ttk.Label(right, text="Translated Text").pack(anchor="w")
        self.output_text = tk.Text(right, wrap="word", height=18, state="disabled")
        self.output_text.pack(fill="both", expand=True, pady=(4, 0))

        meta = ttk.Frame(right)
        meta.pack(fill="x", pady=6)
        self.status_var = tk.StringVar(value="Ready.")
        ttk.Label(meta, textvariable=self.status_var).pack(side="left")

        self.pack(fill="both", expand=True)

    def _parse_code(self, combo_value: str) -> str:
        # Expect "xx — Name"
        return normalize_lang_code((combo_value or "auto").split("—", 1)[0].strip())

    def _on_translate(self) -> None:
        text = self.input_text.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("No Text", "Please enter text to translate.")
            return

        src = self._parse_code(self.src_var.get())
        dest = self._parse_code(self.dest_var.get())

        if src == dest and src != "auto":
            messagebox.showinfo("Same Language", "Source and target languages are the same.")
            return

        self.status_var.set("Translating...")
        self.root.update_idletasks()
        try:
            result = self.service.translate(text, src=src, dest=dest)
        except Exception as exc:
            messagebox.showerror("Translation Error", str(exc))
            self.status_var.set("Error.")
            return

        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", result.text)
        self.output_text.configure(state="disabled")

        detected = result.detected_src or result.src
        if src == "auto" and detected:
            self.status_var.set(f"Done. Detected: {detected} → {result.dest}")
        else:
            self.status_var.set(f"Done. {result.src} → {result.dest}")


def run_app() -> None:
    app = TranslatorApp()
    app.root.mainloop()
