#!/usr/bin/env python3
"""Read-only audit of awesome-speech-audio ledger, summary and prior anchors."""
import argparse
from collections import Counter
from pathlib import Path
import re

KEYS = ("tts", "asr", "assistant", "denoise", "sr", "vad", "speaker", "qwen")
MARKS = ("🟢", "🟡", "🔵", "⚪")
HEADERS = ("模型/工程", "发布时间", "GitHub", "HuggingFace", "参数量", "精度/指标", "速度", "语言", "AXERA 状态")

def cells(line):
    return [s.strip() for s in re.split(r"(?<!\\)\|", line.strip().strip("|"))]

def table(text, heading):
    section = re.search(r"^#{2,5}\s+" + re.escape(heading) + r"\s*$", text, re.M)
    if not section:
        return []
    lines = text[section.end():].splitlines()
    start = next((i for i,l in enumerate(lines) if l.lstrip().startswith("|")), None)
    if start is None:
        return []
    result = []
    for line in lines[start:]:
        if not line.lstrip().startswith("|"):
            break
        result.append(cells(line))
    return result

def label(row):
    s = re.split(r"<br\s*/?>", row[0], maxsplit=1)[0]
    return re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", s).strip("* ").casefold()

def anchors(text):
    return re.findall(r'<a\s+(?:id|name)="([^"]+)"', text)

def audit(root, baseline=None):
    errors, warnings, counts = [], [], {}
    for key in KEYS:
        p = root / "topics" / (key + ".md")
        if not p.is_file():
            errors.append(f"{key}: topic missing")
            continue
        t = p.read_text(encoding="utf-8")
        main = table(t, "完整收录表")
        if len(main) < 2 or tuple(main[0]) != HEADERS:
            errors.append(f"{key}: canonical 9-column header missing/changed")
            continue
        rows = main[2:]
        if len(rows) < 10:
            errors.append(f"{key}: fewer than 10 rows")
        ids = anchors(t)
        if len(set(ids)) != len(ids):
            errors.append(f"{key}: repeated explicit anchor")
        names, state = set(), Counter()
        for row in rows:
            if len(row) != 9 or not all(row):
                errors.append(f"{key}: malformed row {row[:1]}")
                continue
            name = label(row)
            if name in names:
                errors.append(f"{key}: duplicate name/version {name}")
            names.add(name)
            symbols = [m for m in MARKS if m in row[-1]]
            if len(symbols) != 1:
                errors.append(f"{key}: invalid status {name}")
            else:
                state[symbols[0]] += 1
                if symbols[0] != "⚪" and "https://" not in row[-1]:
                    warnings.append(f"{key}: {name} status direct evidence may be in detail; verify")
            if not re.search(r"https://github\.com/[\w.-]+/[\w.-]+", row[2]):
                warnings.append(f"{key}: {name} GitHub link missing (check historical HF-only)")
            for a in re.findall(r"\]\(#([^)]+)\)", row[0]):
                if a not in ids:
                    warnings.append(f"{key}: {name} anchor #{a} not explicit; check rendered heading anchor")
            date = re.search(r"\b(20\d{2})\b", row[1])
            if date and int(date[1]) < 2019:
                errors.append(f"{key}: {name} dated before 2019 in canonical table")
        if sum(state.values()) != len(rows):
            errors.append(f"{key}: state count inconsistent")
        if baseline:
            old = baseline / "topics" / (key + ".md")
            if old.is_file():
                prev = old.read_text(encoding="utf-8")
                missing_ids = set(anchors(prev)) - set(ids)
                if missing_ids:
                    errors.append(f"{key}: removed anchors {sorted(missing_ids)}")
                old_rows = table(prev, "完整收录表")[2:]
                missing = {label(r) for r in old_rows if r} - names
                if missing:
                    warnings.append(f"{key}: removed/renamed model labels {sorted(missing)}; inspect diff")
        counts[key] = (len(rows), state)

    p = root / "README.md"
    if not p.is_file():
        errors.append("README missing")
    else:
        readme = p.read_text(encoding="utf-8")
        summary = table(readme, "类别导航")
        expected_header = ["类别", "收录数", "🟢已适配", "⚪待核实", "优先级", "跳转"]
        if not summary or summary[0] != expected_header:
            errors.append("README category summary schema changed; inspect")
        for key in KEYS:
            if key not in counts:
                continue
            total, state = counts[key]
            found = [r for r in summary[2:] if r and f"(topics/{key}.md)" in r[0]]
            if len(found) != 1 or len(found[0]) != 6:
                errors.append(f"README: missing/duplicate summary row {key}")
                continue
            expected = [str(total), str(state["🟢"]), str(state["⚪"])]
            if found[0][1:4] != expected:
                errors.append(f"README: {key} summary {found[0][1:4]} != {expected}")
        if len(counts) == len(KEYS):
            total = sum(x[0] for x in counts.values())
            badges = re.findall(r"img\.shields\.io/badge/entries-(\d+)-", readme)
            if badges != [str(total)]:
                errors.append(f"README: entries badge must equal {total}")
            totals = Counter()
            for _, state in counts.values():
                totals.update(state)
            synopsis = next((line for line in readme.splitlines() if line.startswith("总计")), "")
            reported = re.search(r"总计\s+\*\*(\d+)\*\*", synopsis)
            if not reported or int(reported[1]) != total:
                errors.append(f"README: total text must equal {total}")
            for mark in MARKS:
                match = re.search(re.escape(mark) + r"\s*(\d+)", synopsis)
                if not match or int(match[1]) != totals[mark]:
                    errors.append(f"README: total {mark} must equal {totals[mark]}")
    print("category | total | official | related | community | pending")
    for key, (total, state) in counts.items():
        print(key, total, *(state[m] for m in MARKS), sep=" | ")
    for level, issues in (("WARNING", warnings), ("ERROR", errors)):
        for issue in issues:
            print(level + ": " + issue)
    print(f"{len(errors)} errors; {len(warnings)} warnings. Remote links, evidence and relative links require separate verification.")
    return bool(errors)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("--baseline", type=Path, help="Optional prior checkout; detect removed anchors/labels")
    args = parser.parse_args()
    raise SystemExit(int(audit(args.repo, args.baseline)))

