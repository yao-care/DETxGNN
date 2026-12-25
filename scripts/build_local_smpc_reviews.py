#!/usr/bin/env python3
"""藥物頁的「在地仿單（SmPC）」區塊 —— DETxGNN 薄殼（2026-12-25 建）。

共用程式在母 repo `.claude/local_smpc_lib.py`，adapter 在 `.claude/local_smpc_ema.py`，
兩份都由 .claude/sync_site_tools.py 同步到 `tools/txgnn/.claude/`；本檔只給一份設定
（adapter 名、語言、段落的在地字樣、從許可證快照取哪個欄位當鍵、頁面文字），
不重複實作抓取、切段、節錄、gate。做法與理由同 NlTxGNN 試點（2026-12-25）。

德國沒有國家級 SmPC 全文庫（PharmNet.Bund AMIS 2026-12-25 實測 404，見母目錄
`.claude/LOCAL_SOURCES_20261225.md` B 表），所以德文仿單只能走 EMA 的德文 EPAR（集中許可藥品）。

為什麼取 4.1（Anwendungsgebiete）：頁面上原本沒有任何地方寫「這個藥核准治什麼」；5.1 講的是
藥效學／作用機轉，跟頁面既有的作用機轉區塊（取自美國 FDA 仿單）重複。
**不翻譯**：原文本來就是德文（本站語言），所以 2026-11-19 的「當地語言摘要＋英文原文」與
auto_translate、譯文 gate 一律不跑，也不相依 claude CLI。

鍵：`snapshots/de_licenses.json.gz` 的 own（EMA product number）→ EMA medicines report 完全比對。
  對不到就列待查，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。

用法：見 FITxGNN／NlTxGNN 同名檔（--cache／--list／--check／--verify）。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402
import local_smpc_ema as EMA  # noqa: E402,F401

DOCS = ROOT / "docs"

CFG = {
    "site": "DETxGNN",
    "label": "在地仿單（SmPC）區塊",
    "adapter": "ema",
    "lang": "de",
    "prefix": "de-lsmpc",
    "key_name": "EMA-Produktnummer",
    "heading": "## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)",
    "before": [r"^## Zytotoxizität\b", r"^## Sicherheits\S*\b", r"^## Fazit\b",
               r"^<!-- review:begin log -->", r"^## Prüfprotokoll\b", r"^## Haftungsausschluss\b"],
    "section": "4.1 Anwendungsgebiete",
    "head_re": re.compile(r"^[ \t\x0c]*4[.,]?1[.)]?[ \t]*\n?\s*Anwendungsgebiete?[ \t]*:?[ \t]*$", re.M),
    "next_re": re.compile(r"^[ \t\x0c]*4[.,]?2[.)]?(?:[ \t]|\n)", re.M),
    "excerpt_opts": {"min_len": 60, "max_sent": 4, "max_len": 700, "hard_max": 1100,
                     "max_lines": 8, "min_total": 8},
    "junk_re": re.compile(r"^(?:Seite\s*\d|EMA/|EMEA/)", re.I),
    "indication_words": re.compile(
        r"angezeigt|Anwendungsgebiet|Behandlung|behandelt|Vorbeugung|Prophylaxe|Linderung|"
        r"angewendet|bestimmt|Diagnos|Impfung|Substitution|Anästhesie|Erwachsene|Patienten|Kinder", re.I),
    # 原條件不動，另加一組：4.1 有時只是一串病名，沒有任何適應症動詞（例「Hypertonie.」）
    "not_indication": re.compile(r"^\s*(?:Dosierung|Gegenanzeigen|Überempfindlichkeit|Warnhinweise|"
                                 r"Die empfohlene Dosis|Art der Anwendung)", re.I),
    "snapshot": ROOT / "snapshots" / "de_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "uncertain_source": "local smpc",
    "uncertain_issue": "Für diese Seite wurde kein deutschsprachiger Abschnitt 4.1 der Fachinformation gefunden",
    "doc_lang_re": re.compile(r"ZUSAMMENFASSUNG DER MERKMALE DES ARZNEIMITTELS|Anwendungsgebiete|"
                              r"Dosierung und Art der Anwendung"),
    # 找不到來源時寫進待查清單的原因（共用程式的預設值是試點站的荷蘭文，這裡改成本站語言）
    "why_wrong_lang": "kein deutschsprachiges Dokument (EMA lieferte eine andere Sprachfassung)",
    "why_no_section": "kein Abschnitt {section}",
    "why_unusable": "(Abschnitt {section} ohne brauchbaren Text)",
    "why_no_key": "keine {key} für dieses Arzneimittel in {snap}",
    "max_candidates": 4,
    "via": "EMA, medicines report (xlsx) + EPAR-Fachinformation (PDF)",
    "lead": ("Der folgende Text ist wörtlich aus Abschnitt {section} der deutschsprachigen Fachinformation "
             "(Zusammenfassung der Merkmale des Arzneimittels) von {product} übernommen "
             "(EMA-Produktnummer {licence_id}), so wie sie von der {regulator} veröffentlicht wurde. "
             "Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine "
             "Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes "
             "zugelassenes Anwendungsgebiet haben."),
    "tail": ("Quelle: [{title}]({url}), Abschnitt {section}; EMA-Produktnummer {licence_id}; "
             "Fachinformation aktualisiert am {doc_date}; abgerufen am {accessed}."),
    "source_title": "{product} — Fachinformation ({regulator})",
    "summary": "Abschnitt {section} der deutschen Fachinformation von {product} als Zitat ergänzt",
    "finding": ("頁面原本沒有德文核准適應症的原文（快速總覽只有許可證品項數，沒有適應症文字）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 EMA 的德文 EPAR Fachinformation 4.1 原文節錄補上一個區塊，"
                "附可點的出處、EMA 產品編號、更新日與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("Das zugelassene Anwendungsgebiet stand nicht in den für diesen Bericht zusammengestellten Daten; "
             "dieser Abschnitt zitiert Abschnitt {section} der deutschen Fachinformation ({regulator})."),
    "method": "scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 tools/txgnn/.claude/local_smpc_lib.py、local_smpc_ema.py）",
    "reason_no_candidate": ("unter den {n} EMA-Produktnummern dieses Arzneimittels gibt es kein zugelassenes "
                            "Monopräparat (Kombinationspräparate werden nicht verwendet)"),
    "reason_no_section": "in den gefundenen deutschen Fachinformationen gibt es keinen brauchbaren Abschnitt {section}",
}


def gate_errors():
    """gate（scripts/check_seo_docs.py）用：共用四項＋本 adapter 的語言檢查（第五項）。"""
    return L.gate_errors(CFG) + EMA.lang_gate_errors(CFG)


if __name__ == "__main__":
    # --check 走本檔的 gate_errors（共用四項＋語言那一項）；共用程式的 main 只跑共用四項，
    # 兩邊要一樣，不然命令列看起來過了、check_seo_docs.py 卻擋。
    if "--check" in sys.argv[1:]:
        _errs = gate_errors()
        for _e in _errs:
            print("  -", _e)
        print(f"{CFG['label']}守門：{'✗ ' + str(len(_errs)) + ' 項' if _errs else '✓'}")
        sys.exit(1 if _errs else 0)
    sys.exit(L.main(CFG))
