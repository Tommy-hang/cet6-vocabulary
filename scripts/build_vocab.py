#!/usr/bin/env python3
"""
CET-6 1600 Core Extension Vocabulary Validator & Builder.

Validates all 32 unit JSON files against data/manifest_1600.json and compiles:
  - docs/           : 32 Markdown unit books + 00_词汇库总索引.md
  - anki/           : 4 UTF-8-BOM Anki CSV flashcard decks
  - checklists/     : 3 English-only self-test checklists
  - data/vocab_bundle.js : Offline/Web JS data bundle powering index.html

Usage:
  python scripts/build_vocab.py          # validate & rebuild all artifacts
  python scripts/build_vocab.py --check  # validate only (for CI)
"""

import argparse
import csv
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DOCS_DIR = ROOT / "docs"
ANKI_DIR = ROOT / "anki"
CHECK_DIR = ROOT / "checklists"
MANIFEST_PATH = DATA_DIR / "manifest_1600.json"

TIER_SUBDIRS = {
    "Tier 1": "01_维克多较难词与熟词生义",
    "Tier 2": "02_AWL学术核心与真题超高频",
    "Tier 3": "03_高频进阶与八大主题词",
}


def get_tier_key(tier_name: str) -> str:
    for k in TIER_SUBDIRS:
        if tier_name.startswith(k):
            return k
    return "Tier 3"


def validate_and_load():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    all_units = []
    errors = []
    seen_words = {}

    for u in manifest:
        unum = u["unit"]
        fpath = DATA_DIR / f"unit_{unum:02d}.json"
        if not fpath.exists():
            errors.append(f"MISSING file: {fpath.name}")
            continue
        try:
            raw = fpath.read_text(encoding="utf-8").strip()
            if raw.startswith("```"):
                raw = re.sub(r"^```[a-zA-Z]*\n", "", raw)
                raw = re.sub(r"\n```$", "", raw).strip()
            items = json.loads(raw)
        except Exception as e:
            errors.append(f"JSON PARSE ERROR in {fpath.name}: {e}")
            continue

        if not isinstance(items, list):
            errors.append(f"{fpath.name}: root is not a list")
            continue

        expected_words = [w.lower() for w in u["words"]]
        actual_words = [str(it.get("word", "")).lower().strip() for it in items]

        missing = [w for w in expected_words if w not in actual_words]
        extra = [w for w in actual_words if w not in expected_words]
        if len(items) != len(expected_words) or missing or extra:
            errors.append(
                f"{fpath.name}: count={len(items)}/{len(expected_words)}, missing={missing[:10]}, extra={extra[:10]}"
            )

        cleaned_items = []
        for idx, it in enumerate(items):
            w = str(it.get("word", "")).strip()
            lw = w.lower()
            if lw in seen_words:
                errors.append(f"DUPLICATE word '{w}' in unit {unum} (first in unit {seen_words[lw]})")
            seen_words[lw] = unum

            uk = str(it.get("uk", "")).strip()
            us = str(it.get("us", "")).strip()
            senses = it.get("senses", [])
            syn = it.get("syn", [])
            ant = it.get("ant", [])
            forms = str(it.get("forms", "")).strip()
            colloc = it.get("colloc", [])
            tags = it.get("tags", [])

            if not uk or not us:
                errors.append(f"{fpath.name} [{w}]: missing IPA uk/us")
            if not isinstance(senses, list) or len(senses) == 0:
                errors.append(f"{fpath.name} [{w}]: missing senses")
            else:
                for si, s in enumerate(senses):
                    if not s.get("def") or not s.get("ex") or not s.get("zh"):
                        errors.append(f"{fpath.name} [{w}] sense {si}: missing def/ex/zh")
            if not syn:
                errors.append(f"{fpath.name} [{w}]: empty syn")
            if not ant:
                errors.append(f"{fpath.name} [{w}]: empty ant")
            if not forms:
                errors.append(f"{fpath.name} [{w}]: empty forms")

            cleaned_items.append({
                "id": f"u{unum:02d}_{idx+1:02d}",
                "unit": unum,
                "tier": u["tier"],
                "topic": u["topic"],
                "word": w,
                "uk": uk,
                "us": us,
                "tags": tags if isinstance(tags, list) else [str(tags)],
                "senses": senses,
                "syn": syn if isinstance(syn, list) else [str(syn)],
                "ant": ant if isinstance(ant, list) else [str(ant)],
                "forms": forms,
                "colloc": colloc if isinstance(colloc, list) else [str(colloc)],
            })

        all_units.append({
            "unit": unum,
            "tier": u["tier"],
            "topic": u["topic"],
            "words": cleaned_items,
        })

    return all_units, errors


def render_unit_md(unit_obj: dict) -> str:
    unum = unit_obj["unit"]
    lines = [
        f"# Unit {unum:02d}：{unit_obj['topic']}",
        "",
        f"> **所属层级**：{unit_obj['tier']} ｜ **词量**：{len(unit_obj['words'])} 词 ｜ **建议节奏**：精背 25 分钟 + 配套网页闪卡自测 10 分钟",
        "",
        "---",
        "",
    ]
    for i, w in enumerate(unit_obj["words"], 1):
        tag_str = " ".join(f"`{t}`" for t in w["tags"])
        lines.append(f"### {i:02d}. {w['word']}  `英 {w['uk']}` `美 {w['us']}` {tag_str}")
        lines.append("")
        lines.append("- **一词多义 & 学术语境例句**：")
        for si, s in enumerate(w["senses"], 1):
            pos = s.get("pos", "").strip()
            pos_fmt = f"`{pos}` " if pos else ""
            lines.append(f"  {si}. {pos_fmt}**{s['def']}**")
            lines.append(f"     > *{s['ex']}*")
            lines.append(f"     > {s['zh']}")
        lines.append(f"- **近义词 / 同义替换**：{', '.join(f'`{x}`' for x in w['syn'])}")
        lines.append(f"- **反义词**：{', '.join(f'`{x}`' for x in w['ant'])}")
        lines.append(f"- **词形变换**：{w['forms']}")
        if w["colloc"]:
            lines.append(f"- **高频搭配**：{' · '.join(f'`{c}`' for c in w['colloc'])}")
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)


def make_anki_back_html(w: dict) -> str:
    parts = [
        f"<div style='font-size:13px;color:#64748b;margin-bottom:6px;'>Unit {w['unit']:02d} · {html.escape(w['topic'])}</div>",
        "<ol style='text-align:left;padding-left:18px;margin:6px 0;'>",
    ]
    for s in w["senses"]:
        pos = html.escape(s.get("pos", ""))
        dfn = html.escape(s.get("def", ""))
        ex = html.escape(s.get("ex", ""))
        zh = html.escape(s.get("zh", ""))
        parts.append(
            f"<li style='margin-bottom:8px;'><b>[{pos}] {dfn}</b><br>"
            f"<i style='color:#1e3a8a;'>{ex}</i><br>"
            f"<span style='color:#475569;font-size:13px;'>{zh}</span></li>"
        )
    parts.append("</ol>")
    syn = html.escape(" / ".join(w["syn"]))
    ant = html.escape(" / ".join(w["ant"]))
    forms = html.escape(w["forms"])
    colloc = html.escape(" · ".join(w["colloc"]))
    parts.append("<div style='text-align:left;font-size:13px;border-top:1px solid #e2e8f0;padding-top:6px;'>")
    parts.append(f"<b>近义：</b>{syn}<br>")
    parts.append(f"<b>反义：</b>{ant}<br>")
    parts.append(f"<b>词形：</b>{forms}<br>")
    if colloc:
        parts.append(f"<b>搭配：</b>{colloc}")
    parts.append("</div>")
    return "".join(parts)


def write_anki_csv(path: Path, words: list):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Front", "Back", "Tags"])
        for w in words:
            front = (
                f"<div style='font-size:28px;font-weight:700;'>{html.escape(w['word'])}</div>"
                f"<div style='font-size:14px;color:#64748b;margin-top:6px;'>英 {html.escape(w['uk'])} &nbsp; 美 {html.escape(w['us'])}</div>"
            )
            back = make_anki_back_html(w)
            tag_str = f"CET6 Unit{w['unit']:02d} {get_tier_key(w['tier']).replace(' ', '')}"
            writer.writerow([front, back, tag_str])


def build_all(check_only: bool = False) -> bool:
    all_units, errors = validate_and_load()
    if errors:
        print(f"VALIDATION FOUND {len(errors)} ISSUE(S):")
        for e in errors[:40]:
            print("  -", e)
        if len(errors) > 40:
            print(f"  ... and {len(errors) - 40} more")
        return False

    flat_words = [w for u in all_units for w in u["words"]]
    total_senses = sum(len(w["senses"]) for w in flat_words)
    print(f"VALIDATION PASSED! {len(all_units)} units, {len(flat_words)} unique words, {total_senses} senses.")
    if check_only:
        return True

    # 1. Write 32 Markdown files + Index
    index_lines = [
        "# 六级 1600 核心拓展词汇库总索引（维克多进阶 + AWL高频 + 八大主题）",
        "",
        f"> **规模**：共 **32 个 Unit × 50 词 = {len(flat_words)} 核心主词**（累计 **{total_senses} 条精细释义**，含词形变换辐射 **4,500+ 学术词形**），零重复、全 A–Z 覆盖。",
        "> **在线交互背测**：[CET-6 FlashMaster 1600 在线网页版](https://tommy-hang.github.io/cet6-vocabulary/)（或本地直接打开仓库根目录 `index.html`）",
        "> **配套写作与翻译语料**：[CET-6 WritingStudio 精背馆](https://tommy-hang.github.io/cet6-writing/) ｜ [GitHub 写作语料仓库](https://github.com/Tommy-hang/cet6-writing)",
        "",
        "## 配套专项文档",
        "- [04_阅读黄金同义替换与词根速查.md](04_阅读黄金同义替换与词根速查.md) — 12 组阅读同义替换矩阵 + 30 组核心词根词缀",
        "",
    ]

    grouped = {"Tier 1": [], "Tier 2": [], "Tier 3": []}
    for u in all_units:
        tkey = get_tier_key(u["tier"])
        subdir = DOCS_DIR / TIER_SUBDIRS[tkey]
        subdir.mkdir(parents=True, exist_ok=True)
        safe_topic = re.sub(r'[\\/:*?"<>|\s()（）]+', "_", u["topic"]).strip("_")
        fname = f"Unit_{u['unit']:02d}_{safe_topic}.md"
        (subdir / fname).write_text(render_unit_md(u), encoding="utf-8")
        grouped[tkey].append((u, f"{TIER_SUBDIRS[tkey]}/{fname}"))

    for tkey, label in [
        ("Tier 1", "## Tier 1 · 维克多较难词与熟词生义/僻义排雷（Unit 01–05，250 词｜必先突破！）"),
        ("Tier 2", "## Tier 2 · AWL 学术核心差集与六级超高频实词（Unit 06–21，800 词｜提分主力！）"),
        ("Tier 3", "## Tier 3 · 高频核心进阶与八大真题主题词（Unit 22–32，550 词｜冲刺高分！）"),
    ]:
        index_lines.append(label)
        index_lines.append("")
        for u, rel in grouped[tkey]:
            sample = ", ".join(w["word"] for w in u["words"][:6])
            index_lines.append(f"- [Unit {u['unit']:02d}：{u['topic']}]({rel}) — 50 词（示例：`{sample}` 等）")
        index_lines.append("")

    (DOCS_DIR / "00_词汇库总索引.md").write_text("\n".join(index_lines), encoding="utf-8")

    # 2. Write Anki CSVs
    write_anki_csv(ANKI_DIR / "CET6_全部1600核心拓展词_Anki导入.csv", flat_words)
    for tkey, fname in [
        ("Tier 1", "CET6_Tier1_维克多较难与熟词生义250词.csv"),
        ("Tier 2", "CET6_Tier2_AWL与真题超高频800词.csv"),
        ("Tier 3", "CET6_Tier3_高频进阶与八大主题550词.csv"),
    ]:
        sub_words = [w for w in flat_words if get_tier_key(w["tier"]) == tkey]
        write_anki_csv(ANKI_DIR / fname, sub_words)

    # 3. Write Printable English-only Self-Test Checklists
    CHECK_DIR.mkdir(parents=True, exist_ok=True)
    for tkey, fname in [
        ("Tier 1", "Tier1_熟词生义与较难词_250词自测表.md"),
        ("Tier 2", "Tier2_AWL核心超高频_800词自测表.md"),
        ("Tier 3", "Tier3_高频进阶与主题词_550词自测表.md"),
    ]:
        clines = [
            f"# {fname.replace('.md', '').replace('_', ' ')}",
            "",
            "> **使用方式**：遮挡原文档，逐词口头说出**所有核心义项（尤其是熟词僻义）**，卡壳超过 2 秒即打勾标出，当晚重点二刷。",
            "",
        ]
        for u in all_units:
            if get_tier_key(u["tier"]) != tkey:
                continue
            clines.append(f"## Unit {u['unit']:02d}：{u['topic']}")
            clines.append("")
            clines.append("| # | 单词 | 音标（英） | 熟记 | 卡壳/重刷 | 单词 | 音标（英） | 熟记 | 卡壳/重刷 |")
            clines.append("| :-: | :--- | :--- | :-: | :-: | :--- | :--- | :-: | :-: |")
            ws = u["words"]
            for i in range(0, len(ws), 2):
                a = ws[i]
                b = ws[i + 1] if i + 1 < len(ws) else None
                if b:
                    clines.append(
                        f"| {i+1:02d}/{i+2:02d} | **{a['word']}** | `{a['uk']}` | [ ] | [ ] | **{b['word']}** | `{b['uk']}` | [ ] | [ ] |"
                    )
                else:
                    clines.append(
                        f"| {i+1:02d} | **{a['word']}** | `{a['uk']}` | [ ] | [ ] | | | | |"
                    )
            clines.append("")
        (CHECK_DIR / fname).write_text("\n".join(clines), encoding="utf-8")

    # 4. Write JS Bundle for Web App
    bundle_vocab = {
        "generatedAt": "2026-12-08",
        "totalWords": len(flat_words),
        "units": [
            {"unit": u["unit"], "tier": u["tier"], "topic": u["topic"], "count": len(u["words"])}
            for u in all_units
        ],
        "words": flat_words,
    }
    (DATA_DIR / "vocab_bundle.js").write_text(
        "window.CET6_VOCAB_DATA = " + json.dumps(bundle_vocab, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    print("ALL VOCABULARY ARTIFACTS BUILT SUCCESSFULLY!")
    print(f"  - Markdown units : {len(all_units)} files in {DOCS_DIR}")
    print(f"  - Anki CSV decks : 4 files in {ANKI_DIR}")
    print(f"  - Checklists     : 3 files in {CHECK_DIR}")
    print(f"  - Web JS bundle  : data/vocab_bundle.js ({len(flat_words)} words)")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate & build CET-6 1600 vocabulary suite.")
    parser.add_argument("--check", action="store_true", help="Validate JSON units without writing files.")
    args = parser.parse_args()
    if not build_all(check_only=args.check):
        raise SystemExit(1)
