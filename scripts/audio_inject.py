#!/usr/bin/env python3
"""Inject an audio player into chapter pages that have audiobook files.

Audio lives as GitHub release assets (tag audiobook-<lang>, one mp3 per
chapter) — Pages can't hold hundreds of megabytes of audio, release assets
stream fine (range requests supported).

Manifests live in the repo at audio-manifest/<lang>.json (produced by
`bookbabel voice`):
    [{"slug": "chapter_9", "title": "...", "file": "chapter_9.mp3",
      "duration_s": 1234, ...}, ...]

For each entry, book/<lang>/<slug>.html gets a player right after the first
</h1> inside <main>: native <audio controls preload="none">, playback-rate
buttons and localStorage position memory. Pages without audio are untouched.

Usage:
    python3 scripts/audio_inject.py book \
        https://github.com/alexpozdnyakof/mastering-ethereum-2/releases/download
"""

import json
import sys
from pathlib import Path

BASE = Path(sys.argv[1] if len(sys.argv) > 1 else "book")
RELEASES = (sys.argv[2] if len(sys.argv) > 2 else
            "https://github.com/alexpozdnyakof/mastering-ethereum-2/releases/download"
            ).rstrip("/")
MANIFESTS = Path("audio-manifest")

LISTEN_LABEL = {
    "ru": "Слушать главу",
    "en": "Listen to this chapter",
}
LISTEN_DEFAULT = "Listen to this chapter"

PLAYER = """
<div class="ab-player" style="border:1px solid #30363d;border-radius:12px;
padding:.8rem 1rem;margin:1rem 0 1.5rem;font-size:.9rem">
  <div style="display:flex;justify-content:space-between;align-items:center;
  margin-bottom:.5rem;color:#8b949e">
    <span>🎧 {label} · {mins} min</span>
    <span class="ab-rates" data-slug="{slug}">
      <button data-rate="1">1x</button><button data-rate="1.25">1.25x</button><button data-rate="1.5">1.5x</button><button data-rate="2">2x</button>
    </span>
  </div>
  <audio controls preload="none" style="width:100%"
    src="{releases}/audiobook-{lang}/{file}"></audio>
</div>
<script>
(function () {{
  var box = document.currentScript.previousElementSibling;
  var audio = box.querySelector("audio");
  var key = "ab-pos-{lang}-{slug}";
  var rateKey = "ab-rate";
  var savedRate = parseFloat(localStorage.getItem(rateKey) || "1");
  if (savedRate !== 1) audio.playbackRate = savedRate;
  audio.addEventListener("loadedmetadata", function () {{
    var pos = parseFloat(localStorage.getItem(key) || "0");
    if (pos > 10 && pos < audio.duration - 10) audio.currentTime = pos;
  }});
  audio.addEventListener("timeupdate", function () {{
    localStorage.setItem(key, String(audio.currentTime));
  }});
  box.querySelectorAll(".ab-rates button").forEach(function (b) {{
    b.style.cssText = "background:none;border:1px solid #30363d;border-radius:6px;" +
      "color:#8b949e;cursor:pointer;margin-left:.25rem;padding:.1rem .45rem;font-size:.8rem";
    b.addEventListener("click", function () {{
      audio.playbackRate = parseFloat(b.dataset.rate);
      localStorage.setItem(rateKey, b.dataset.rate);
    }});
  }});
}})();
</script>"""


def fmt_mins(duration_s):
    return max(1, round(duration_s / 60))


def process_lang(lang, entries):
    pages_dir = BASE / lang
    if not pages_dir.is_dir():
        print(f"audio_inject: {lang}: страницы не собраны, пропуск")
        return 0
    label = LISTEN_LABEL.get(lang, LISTEN_DEFAULT)
    count = 0
    for e in entries:
        page = pages_dir / f"{e['slug']}.html"
        if not page.exists():
            continue
        text = page.read_text(encoding="utf-8")
        if "ab-player" in text:  # идемпотентность
            continue
        player = PLAYER.format(
            label=label,
            mins=fmt_mins(e.get("duration_s", 0)),
            slug=e["slug"],
            lang=lang,
            file=e["file"],
            releases=RELEASES,
        )
        # после первого заголовка главы внутри <main> (в шапке mdbook тоже
        # есть h1 с названием книги — его пропускаем)
        main_idx = text.find("<main")
        idx = text.find("</h1>", main_idx if main_idx != -1 else 0)
        if idx != -1:
            idx += len("</h1>")
        elif main_idx != -1:
            idx = text.find(">", main_idx) + 1
        else:
            continue
        page.write_text(text[:idx] + player + text[idx:], encoding="utf-8")
        count += 1
    return count


def main():
    if not MANIFESTS.is_dir():
        print("audio_inject: audio-manifest/ нет, пропуск")
        return
    total = 0
    for manifest in sorted(MANIFESTS.glob("*.json")):
        lang = manifest.stem
        entries = json.loads(manifest.read_text(encoding="utf-8"))
        n = process_lang(lang, entries)
        print(f"audio_inject: {lang}: плеер на {n} страницах")
        total += n
    print(f"audio_inject: всего {total} страниц")


if __name__ == "__main__":
    main()
