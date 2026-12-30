#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dsc_yt_t - Download all videos from a YouTube or Twitch channel.
Cross-platform CLI/GUI-friendly core.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Optional, Callable

APP_NAME = "dsc_yt_t"
VERSION = "1.0.0"


def _default_download_dir() -> Path:
    home = Path.home()
    # common locations
    candidates = [
        home / "Downloads" / APP_NAME,
        home / "Descargas" / APP_NAME,
        home / "Download" / APP_NAME,
    ]
    for c in candidates:
        if c.parent.exists():
            return c
    return home / APP_NAME


def find_yt_dlp() -> Optional[str]:
    # prefer local/venv, then PATH
    names = ["yt-dlp", "yt-dlp.exe"]
    for n in names:
        p = shutil.which(n)
        if p:
            return p
    # python module fallback
    return None


def yt_dlp_base_cmd() -> List[str]:
    exe = find_yt_dlp()
    if exe:
        return [exe]
    # fallback to python -m yt_dlp
    return [sys.executable, "-m", "yt_dlp"]


def ensure_yt_dlp() -> None:
    cmd = yt_dlp_base_cmd()
    try:
        r = subprocess.run(cmd + ["--version"], capture_output=True, text=True, timeout=30)
        if r.returncode == 0:
            return
    except Exception:
        pass
    # try install
    pip_cmd = [sys.executable, "-m", "pip", "install", "--upgrade", "yt-dlp"]
    print("[INFO] yt-dlp not found or not working. Attempting install:", " ".join(pip_cmd))
    r = subprocess.run(pip_cmd)
    if r.returncode != 0:
        raise RuntimeError(
            "yt-dlp is required but could not be installed automatically. "
            "Install it manually: pip install yt-dlp"
        )


def normalize_url(url: str, platform_hint: str = "auto") -> str:
    url = url.strip()
    if not url:
        raise ValueError("Empty URL")
    # allow bare channel names
    if "://" not in url:
        if platform_hint == "twitch":
            url = f"https://www.twitch.tv/{url.lstrip('@')}"
        else:
            # assume youtube handle/name
            name = url.lstrip("@")
            url = f"https://www.youtube.com/@{name}"
    # normalize youtube channel roots to /videos to avoid shorts/playlists ambiguity when desired
    return url


def detect_platform(url: str) -> str:
    u = url.lower()
    if "twitch.tv" in u:
        return "twitch"
    if "youtube.com" in u or "youtu.be" in u:
        return "youtube"
    return "unknown"


def build_command(
    url: str,
    output_dir: Path,
    platform_hint: str = "auto",
    max_videos: Optional[int] = None,
    quality: str = "best",
    audio_only: bool = False,
    subtitles: bool = False,
    archive: bool = True,
    extra_args: Optional[List[str]] = None,
    cookies_from_browser: Optional[str] = None,
    cookies_file: Optional[str] = None,
    rate_limit: Optional[str] = None,
    sleep_interval: Optional[float] = None,
    dry_run: bool = False,
) -> List[str]:
    url = normalize_url(url, platform_hint)
    plat = detect_platform(url)
    outtmpl = str(output_dir / "%(uploader|channel)s" / "%(upload_date>%Y-%m-%d|unknown)s_%(title).200B_[%(id)s].%(ext)s")

    cmd = yt_dlp_base_cmd() + [
        "--ignore-errors",
        "--no-abort-on-error",
        "--continue",
        "--yes-playlist",
        "--restrict-filenames",
        "--windows-filenames",
        "--write-info-json",
        "--write-thumbnail",
        "--merge-output-format", "mp4",
        "-o", outtmpl,
        "--progress",
        "--console-title",
    ]

    if archive:
        archive_path = output_dir / ".download_archive.txt"
        cmd += ["--download-archive", str(archive_path)]

    if max_videos is not None and max_videos > 0:
        cmd += ["--max-downloads", str(max_videos)]

    if audio_only:
        cmd += ["-x", "--audio-format", "mp3", "--audio-quality", "0"]
    else:
        if quality == "best":
            cmd += ["-f", "bv*+ba/best"]
        elif quality == "1080p":
            cmd += ["-f", "bv*[height<=1080]+ba/b[abr<=192]/best[height<=1080]/best"]
        elif quality == "720p":
            cmd += ["-f", "bv*[height<=720]+ba/b[abr<=160]/best[height<=720]/best"]
        elif quality == "480p":
            cmd += ["-f", "bv*[height<=480]+ba/b[abr<=128]/best[height<=480]/best"]
        elif quality == "audio":
            cmd += ["-x", "--audio-format", "mp3", "--audio-quality", "0"]
        else:
            cmd += ["-f", quality]

    if subtitles:
        cmd += ["--write-subs", "--write-auto-subs", "--sub-langs", "all,-live_chat", "--embed-subs"]

    if cookies_from_browser:
        cmd += ["--cookies-from-browser", cookies_from_browser]
    if cookies_file:
        cmd += ["--cookies", cookies_file]
    if rate_limit:
        cmd += ["--limit-rate", rate_limit]
    if sleep_interval and sleep_interval > 0:
        cmd += ["--sleep-interval", str(sleep_interval)]

    if dry_run:
        cmd += ["--simulate", "--print", "%(webpage_url)s\t%(title)s"]

    # Twitch: include videos/archives/highlights/uploads; for a channel root, yt-dlp handles /videos
    # If user passes a bare twitch channel URL, prefer videos tab.
    if plat == "twitch":
        # if it's just https://www.twitch.tv/<name> with no extra path, point to /videos
        from urllib.parse import urlparse
        pu = urlparse(url)
        parts = [p for p in pu.path.split('/') if p]
        if len(parts) == 1:
            # channel root -> all videos
            url = url.rstrip('/') + "/videos?filter=all&sort=time"

    if extra_args:
        cmd += list(extra_args)

    cmd.append(url)
    return cmd


@dataclass
class DownloadResult:
    command: List[str]
    returncode: int
    output_dir: str
    url: str


def run_download(
    url: str,
    output_dir: Optional[str] = None,
    platform_hint: str = "auto",
    max_videos: Optional[int] = None,
    quality: str = "best",
    audio_only: bool = False,
    subtitles: bool = False,
    archive: bool = True,
    extra_args: Optional[List[str]] = None,
    cookies_from_browser: Optional[str] = None,
    cookies_file: Optional[str] = None,
    rate_limit: Optional[str] = None,
    sleep_interval: Optional[float] = None,
    dry_run: bool = False,
    log_callback: Optional[Callable[[str], None]] = None,
) -> DownloadResult:
    out = Path(output_dir).expanduser().resolve() if output_dir else _default_download_dir().resolve()
    out.mkdir(parents=True, exist_ok=True)
    ensure_yt_dlp()
    norm_url = normalize_url(url, platform_hint)
    cmd = build_command(
        url=norm_url,
        output_dir=out,
        platform_hint=platform_hint,
        max_videos=max_videos,
        quality=quality,
        audio_only=audio_only,
        subtitles=subtitles,
        archive=archive,
        extra_args=extra_args,
        cookies_from_browser=cookies_from_browser,
        cookies_file=cookies_file,
        rate_limit=rate_limit,
        sleep_interval=sleep_interval,
        dry_run=dry_run,
    )

    printable = " ".join(_shell_quote(x) for x in cmd)
    msg = f"[dsc_yt_t] Running: {printable}\n[dsc_yt_t] Output dir: {out}\n"
    if log_callback:
        log_callback(msg)
    else:
        print(msg, end="")

    # Stream output
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        universal_newlines=True,
    )
    assert proc.stdout is not None
    for line in proc.stdout:
        if log_callback:
            log_callback(line)
        else:
            print(line, end="")
    rc = proc.wait()
    # yt-dlp uses 101 when --max-downloads is reached; treat as success.
    if rc == 0 or rc == 101:
        if rc == 101:
            tail = "[dsc_yt_t] Completed (download limit reached).\n"
        else:
            tail = "[dsc_yt_t] Completed successfully.\n"
        rc = 0
    else:
        tail = f"[dsc_yt_t] Finished with exit code {rc}. Some items may have failed; check the log above.\n"
    if log_callback:
        log_callback(tail)
    else:
        print(tail, end="")
    return DownloadResult(command=cmd, returncode=rc, output_dir=str(out), url=norm_url)


def _shell_quote(s: str) -> str:
    if os.name == "nt":
        if not s:
            return '""'
        if any(c in s for c in ' \t"'):
            return '"' + s.replace('"', '\\"') + '"'
        return s
    import shlex
    return shlex.quote(s)


def list_videos(url: str, platform_hint: str = "auto", max_videos: Optional[int] = None) -> int:
    """Print video URLs/titles without downloading."""
    return run_download(
        url=url,
        output_dir=str(_default_download_dir()),
        platform_hint=platform_hint,
        max_videos=max_videos,
        dry_run=True,
        archive=False,
    ).returncode


def self_test() -> int:
    """Quick smoke test: checks yt-dlp availability and URL normalization."""
    print(f"{APP_NAME} v{VERSION}")
    print("Platform:", platform.platform())
    print("Python:", sys.version.split()[0])
    cmd = yt_dlp_base_cmd()
    print("yt-dlp command:", " ".join(cmd))
    try:
        r = subprocess.run(cmd + ["--version"], capture_output=True, text=True, timeout=30)
        print("yt-dlp version:", (r.stdout or r.stderr).strip())
        if r.returncode != 0:
            print("ERROR: yt-dlp not working")
            return 1
    except Exception as e:
        print("ERROR:", e)
        return 1
    # normalization checks
    samples = [
        ("https://www.youtube.com/@NASA", "youtube"),
        ("https://www.twitch.tv/somechannel", "twitch"),
        ("@NASA", "auto"),
    ]
    for u, hint in samples:
        nu = normalize_url(u, hint)
        print(f"normalize({u!r}, {hint}) -> {nu} ({detect_platform(nu)})")
    print("SELF TEST OK")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Download all videos from a YouTube or Twitch channel (uses yt-dlp).",
    )
    p.add_argument("url", nargs="?", help="Channel URL (or @handle / channel name).")
    p.add_argument("-o", "--output", help="Output directory.")
    p.add_argument("-p", "--platform", choices=["auto", "youtube", "twitch"], default="auto", help="Platform hint.")
    p.add_argument("-n", "--max-videos", type=int, default=None, help="Limit number of videos (for testing).")
    p.add_argument("-q", "--quality", default="best", help="best|1080p|720p|480p|audio|<yt-dlp format>")
    p.add_argument("--audio-only", action="store_true", help="Download audio only (mp3).")
    p.add_argument("--subs", action="store_true", help="Download/embed subtitles when available.")
    p.add_argument("--no-archive", action="store_true", help="Do not use download archive (may re-download).")
    p.add_argument("--cookies-browser", help="Browser to read cookies from (e.g. firefox, chrome).")
    p.add_argument("--cookies", help="Path to cookies.txt file.")
    p.add_argument("--rate-limit", help="Download rate limit (e.g. 2M).")
    p.add_argument("--sleep-interval", type=float, help="Seconds to sleep between downloads.")
    p.add_argument("--dry-run", action="store_true", help="List videos without downloading.")
    p.add_argument("--list", action="store_true", help="Alias for --dry-run.")
    p.add_argument("--self-test", action="store_true", help="Run a quick self-test and exit.")
    p.add_argument("--version", action="version", version=f"{APP_NAME} {VERSION}")
    return p


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args, unknown = parser.parse_known_args(argv)

    # Support: dsc_yt_t URL -- <extra yt-dlp args...>
    # Also tolerate options placed after URL (unknown) by re-parsing.
    extra = list(unknown)
    if extra and extra[0] == "--":
        extra = extra[1:]
    # If user placed known options after the URL, argparse may leave them in unknown.
    # Re-parse unknowns that look like our options by merging.
    if extra:
        # try to interpret known args that ended up in unknown
        retry_parser = build_parser()
        # parse only the unknowns as if they were the full arg list (to catch misplaced options)
        try:
            args2, extra2 = retry_parser.parse_known_args(extra)
            # merge: if args2 has non-defaults / url, adopt them
            # simpler: rebuild argv as known-first
            known = []
            # collect recognized from extra by seeing what extra2 dropped
            # easier approach: reparse everything with a permissive pass
        except Exception:
            extra2 = extra
        # pragmatic: reparse original argv with options first by splitting
        # fallback: do a manual second pass
        pass

    # Robust reparsing: handle "URL --option value" by trying both orders.
    if argv is None:
        argv = sys.argv[1:]
    # If first token looks like a URL and there are unknowns, try reparsing with URL moved to end
    if argv and not argv[0].startswith("-") and extra:
        try2, unk2 = parser.parse_known_args([a for a in argv[1:]] + [argv[0]])
        # use try2 if it captured more options
        if unk2 != extra or try2.url:
            args, extra = try2, unk2
            if extra and extra[0] == "--":
                extra = extra[1:]

    if args.self_test:
        return self_test()

    if not args.url:
        parser.print_help()
        return 2

    try:
        res = run_download(
            url=args.url,
            output_dir=args.output,
            platform_hint=args.platform,
            max_videos=args.max_videos,
            quality=args.quality,
            audio_only=args.audio_only,
            subtitles=args.subs,
            archive=not args.no_archive,
            extra_args=extra or None,
            cookies_from_browser=args.cookies_browser,
            cookies_file=args.cookies,
            rate_limit=args.rate_limit,
            sleep_interval=args.sleep_interval,
            dry_run=args.dry_run or args.list,
        )
        return res.returncode
    except KeyboardInterrupt:
        print("\n[dsc_yt_t] Cancelled by user.")
        return 130
    except Exception as e:
        print(f"[dsc_yt_t] ERROR: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
