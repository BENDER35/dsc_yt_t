#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Simple Tkinter GUI for dsc_yt_t."""
from __future__ import annotations

import queue
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from dsc_yt_t import run_download, _default_download_dir, VERSION, APP_NAME


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} v{VERSION}")
        self.geometry("900x620")
        self.minsize(760, 480)
        self.q: queue.Queue[str] = queue.Queue()
        self.worker: threading.Thread | None = None
        self._build()

    def _build(self):
        frm = ttk.Frame(self, padding=12)
        frm.pack(fill=tk.BOTH, expand=True)

        row = 0
        ttk.Label(frm, text="Channel URL / handle (YouTube or Twitch):").grid(row=row, column=0, sticky="w")
        row += 1
        self.url_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.url_var, width=80).grid(row=row, column=0, columnspan=3, sticky="ew", pady=(2, 8))

        row += 1
        ttk.Label(frm, text="Output folder:").grid(row=row, column=0, sticky="w")
        row += 1
        self.out_var = tk.StringVar(value=str(_default_download_dir()))
        out_entry = ttk.Entry(frm, textvariable=self.out_var, width=70)
        out_entry.grid(row=row, column=0, columnspan=2, sticky="ew")
        ttk.Button(frm, text="Browse...", command=self.browse).grid(row=row, column=2, sticky="e", padx=(8, 0))

        row += 1
        opts = ttk.Frame(frm)
        opts.grid(row=row, column=0, columnspan=3, sticky="ew", pady=8)
        for i in range(6):
            opts.columnconfigure(i, weight=1)

        ttk.Label(opts, text="Platform:").grid(row=0, column=0, sticky="w")
        self.platform_var = tk.StringVar(value="auto")
        ttk.Combobox(opts, textvariable=self.platform_var, values=["auto", "youtube", "twitch"], width=10, state="readonly").grid(row=0, column=1, sticky="w")

        ttk.Label(opts, text="Quality:").grid(row=0, column=2, sticky="w")
        self.quality_var = tk.StringVar(value="best")
        ttk.Combobox(opts, textvariable=self.quality_var, values=["best", "1080p", "720p", "480p", "audio"], width=10).grid(row=0, column=3, sticky="w")

        ttk.Label(opts, text="Max videos (0=all):").grid(row=0, column=4, sticky="w")
        self.max_var = tk.StringVar(value="0")
        ttk.Spinbox(opts, from_=0, to=100000, textvariable=self.max_var, width=8).grid(row=0, column=5, sticky="w")

        row += 1
        flags = ttk.Frame(frm)
        flags.grid(row=row, column=0, columnspan=3, sticky="w")
        self.audio_var = tk.BooleanVar(value=False)
        self.subs_var = tk.BooleanVar(value=False)
        self.archive_var = tk.BooleanVar(value=True)
        self.dry_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(flags, text="Audio only (mp3)", variable=self.audio_var).pack(side=tk.LEFT, padx=(0, 12))
        ttk.Checkbutton(flags, text="Subtitles", variable=self.subs_var).pack(side=tk.LEFT, padx=(0, 12))
        ttk.Checkbutton(flags, text="Use download archive (skip already downloaded)", variable=self.archive_var).pack(side=tk.LEFT, padx=(0, 12))
        ttk.Checkbutton(flags, text="Dry run (list only)", variable=self.dry_var).pack(side=tk.LEFT)

        row += 1
        btns = ttk.Frame(frm)
        btns.grid(row=row, column=0, columnspan=3, sticky="ew", pady=(6, 6))
        self.start_btn = ttk.Button(btns, text="Start download", command=self.start)
        self.start_btn.pack(side=tk.LEFT)
        ttk.Button(btns, text="Clear log", command=self.clear_log).pack(side=tk.LEFT, padx=8)
        ttk.Button(btns, text="Quit", command=self.destroy).pack(side=tk.RIGHT)

        row += 1
        ttk.Label(frm, text="Log:").grid(row=row, column=0, sticky="w")
        row += 1
        self.log = tk.Text(frm, height=20, wrap="word")
        self.log.grid(row=row, column=0, columnspan=3, sticky="nsew")
        scroll = ttk.Scrollbar(frm, orient="vertical", command=self.log.yview)
        scroll.grid(row=row, column=3, sticky="ns")
        self.log.configure(yscrollcommand=scroll.set)

        frm.columnconfigure(0, weight=1)
        frm.rowconfigure(row, weight=1)

        self.status_var = tk.StringVar(value="Ready.")
        ttk.Label(frm, textvariable=self.status_var).grid(row=row+1, column=0, columnspan=3, sticky="w", pady=(6, 0))

        self.after(100, self.drain)

    def browse(self):
        d = filedialog.askdirectory(initialdir=self.out_var.get() or str(Path.home()))
        if d:
            self.out_var.set(d)

    def append(self, text: str):
        self.log.insert(tk.END, text)
        self.log.see(tk.END)

    def clear_log(self):
        self.log.delete("1.0", tk.END)

    def start(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Missing URL", "Please enter a YouTube or Twitch channel URL or handle.")
            return
        if self.worker and self.worker.is_alive():
            messagebox.showinfo("Busy", "A download is already running.")
            return
        try:
            max_v = int(self.max_var.get() or "0")
        except ValueError:
            max_v = 0
        max_videos = max_v if max_v > 0 else None
        out = self.out_var.get().strip() or str(_default_download_dir())
        args = dict(
            url=url,
            output_dir=out,
            platform_hint=self.platform_var.get(),
            max_videos=max_videos,
            quality=self.quality_var.get(),
            audio_only=self.audio_var.get(),
            subtitles=self.subs_var.get(),
            archive=self.archive_var.get(),
            dry_run=self.dry_var.get(),
        )
        self.start_btn.config(state=tk.DISABLED)
        self.status_var.set("Running...")
        self.append("\n=== Starting ===\n")

        def worker():
            try:
                res = run_download(**args, log_callback=self.q.put)
                self.q.put(f"\n[GUI] Exit code: {res.returncode}\n")
            except Exception as e:
                self.q.put(f"\n[GUI] ERROR: {e}\n")
            finally:
                self.q.put("__DONE__")

        self.worker = threading.Thread(target=worker, daemon=True)
        self.worker.start()

    def drain(self):
        try:
            while True:
                item = self.q.get_nowait()
                if item == "__DONE__":
                    self.start_btn.config(state=tk.NORMAL)
                    self.status_var.set("Finished.")
                else:
                    self.append(item)
        except queue.Empty:
            pass
        self.after(100, self.drain)


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
