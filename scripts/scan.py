#!/usr/bin/env python3
"""Candidate discovery only. Never edits topic tables or AXERA status."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
TODAY = dt.datetime.now(dt.timezone.utc).date()
CATEGORIES = {
    "tts": ("text-to-speech", "", ("text-to-speech",)),
    "asr": ("automatic-speech-recognition", "", ("speech-recognition", "asr")),
    "assistant": ("audio-text-to-text", "", ("voice-assistant", "speech-to-speech")),
    "denoise": ("audio-source-separation", "", ("speech-enhancement", "noise-suppression")),
    "sr": ("", "audio super resolution", ("audio-super-resolution",)),
    "vad": ("", "voice activity detection", ("voice-activity-detection", "vad")),
    "speaker": ("audio-classification", "", ("speaker-verification", "speaker-recognition")),
    "qwen": ("text-generation", "qwen", ("qwen", "llm")),
}
TOKEN = os.environ.get("GH_TOKEN")
ERRORS = []

def fetch(base, params, label):
    url = base + "?" + urllib.parse.urlencode(params)
    headers = {"User-Agent": "awesome-speech-audio-monthly-scan"}
    if base.startswith("https://api.github.com/"):
        headers["Accept"] = "application/vnd.github+json"
        if TOKEN:
            headers["Authorization"] = "Bearer " + TOKEN
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
            return json.load(response)
    except (OSError, ValueError) as exc:
        ERRORS.append(f"{label}: {type(exc).__name__}: {exc}")
        return None

def safe(value):
    return str(value or "—").replace("|", "\\|").replace("\n", " ").replace("\r", " ").replace("<", "&lt;").replace(">", "&gt;")

def canonical(text):
    return {u.rstrip("/").lower() for u in re.findall(
        r"https://(?:github\.com|huggingface\.co)/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", text)}

def model_url(item):
    mid = item.get("id") or item.get("modelId")
    return "https://huggingface.co/" + mid if mid else ""

def gh_url(item):
    return item.get("html_url", "")

def recent_cutoff():
    try:
        return TODAY.replace(year=TODAY.year - 1).isoformat()
    except ValueError:
        return TODAY.replace(year=TODAY.year - 1, day=28).isoformat()

def scan_category(key, known):
    task, keyword, topics = CATEGORIES[key]
    log, candidates = [], {}
    for order in ("downloads", "lastModified"):
        params = {"sort": order, "direction": -1, "limit": 100}
        if task:
            params["pipeline_tag"] = task
        if keyword:
            params["search"] = keyword
        result = fetch("https://huggingface.co/api/models", params, f"{key}/HF/{order}")
        log.append(f"HF {order}: " + (str(len(result)) if isinstance(result, list) else "失败"))
        for item in result if isinstance(result, list) else []:
            url = model_url(item)
            if url and not url.lower() in known:
                candidates[url.lower()] = (url, "HF", item.get("createdAt"), item.get("lastModified"), item.get("downloads"), item.get("pipeline_tag"))
    for topic in topics:
        query = f"topic:{topic} created:>=2019-01-01 stars:>=10 pushed:>={recent_cutoff()} archived:false"
        result = fetch("https://api.github.com/search/repositories",
                       {"q": query, "sort": "stars", "order": "desc", "per_page": 100},
                       f"{key}/GitHub/{topic}")
        items = result.get("items", []) if isinstance(result, dict) else []
        log.append(f"GH {topic}: " + (f"{len(items)}/{result.get('total_count', '—')}" if isinstance(result, dict) else "失败"))
        for item in items:
            url = gh_url(item)
            if url and url.lower() not in known:
                candidates[url.lower()] = (url, "GitHub", item.get("created_at"), item.get("pushed_at"), item.get("stargazers_count"), item.get("description"))
    return log, candidates

def scan_axera(known):
    # Bounded latest windows, not a comprehensive reconciliation.
    gh = fetch("https://api.github.com/orgs/AXERA-TECH/repos",
               {"sort": "updated", "direction": "desc", "per_page": 100}, "AXERA GitHub")
    hf = fetch("https://huggingface.co/api/models",
               {"author": "AXERA-TECH", "sort": "lastModified", "direction": -1, "limit": 100}, "AXERA HF")
    urls = [gh_url(x) for x in gh] if isinstance(gh, list) else []
    urls += [model_url(x) for x in hf] if isinstance(hf, list) else []
    status = f"GitHub 返回 {len(gh) if isinstance(gh, list) else '失败'}，HF 返回 {len(hf) if isinstance(hf, list) else '失败'}。"
    return status, sorted({u for u in urls if u and u.lower() not in known})

def main():
    known = set()
    for path in (ROOT / "topics").glob("*.md"):
        known.update(canonical(path.read_text(encoding="utf-8")))
    report = [f"# 模型扫描报告 · {TODAY:%Y-%m}", "",
              f"扫描日：{TODAY.isoformat()}（UTC）；仅候选链接，全部需要人工核实。", "",
              "每个查询最多 100 条，不是全量；已有 URL 去重，不代表模型版本去重。HF 候选尚未满足 GitHub/日期/门槛，不自动入主表。", ""]
    for key in CATEGORIES:
        # Per-category deduplication; cross-category relevance still requires review.
        local = canonical((ROOT / "topics" / f"{key}.md").read_text(encoding="utf-8"))
        logs, candidates = scan_category(key, local)
        report += [f"## {key}", "", "；".join(logs) + f"；去重后候选 {len(candidates)}。", "",
                   "| 来源 | 链接 | 建仓 | 最近更新 | stars / downloads | 简介或标签 |", "|---|---|---|---|---:|---|"]
        for url, source, created, updated, popularity, description in candidates.values():
            report.append(f"| {source} | <{url}> | {safe(created)} | {safe(updated)} | {safe(popularity)} | {safe(description)} |")
        report.append("")
    status, candidates = scan_axera(known)
    report += ["## AXERA 待对账", "", status, "仅官方组织新链接线索，不表示具体版本已适配。", ""]
    report += [f"- <{url}>" for url in candidates] or ["- 未发现新增链接（检查下方查询错误）。"]
    report += ["", "## 查询错误", ""] + (["- " + safe(e) for e in ERRORS] or ["- 无。"])
    path = ROOT / "docs" / f"scan-report-{TODAY:%Y-%m}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(path.relative_to(ROOT))
    if ERRORS:
        print(f"ATTENTION: {len(ERRORS)} queries failed; see report.")

if __name__ == "__main__":
    main()
