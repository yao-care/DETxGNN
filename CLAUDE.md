# DETxGNN - Claude CLI 使用指引

本 repo 的維運以母 repo（yao-care/txgnn）CLAUDE.md 為準；本檔只記本站自己的機制。

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」兩節）與 UsTxGNN（第一個試做站）。
本站的規則與程式都在本 repo，頁面上的查核框與查核紀錄表用德文，依據是 EMA 集中許可（medicines output report）；在地字樣集中在 `src/detxgnn/regulatory/site_config.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、免責聲明前的查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/detxgnn/regulatory/page_format.py` | 頁首＝Quick Overview 等級格的**第一個**等級（主預測）；這是本站產線原本的行為（2026-11-12 實測，見 site_config 的 HEADER_RULE_NOTE），不照 Tw 整格取最高。頁首 N/A 且沒有預測的頁不重算 |
| 撤回預測 | `src/detxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `snapshots/de_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/detxgnn/regulatory/licenses.py` | 本站沒有程式產生的許可證表；gate 依快照驗市場段落表格的號碼屬於本藥、狀態列與張數列＝事實層、表格列狀態不跟事實相反 |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依 git 前後版本（或改寫前後目錄）把正文刪改轉成 correct 紀錄；site_config 的 COMMITS／REGEN_COMMITS 是 2026-10-31～11-06 的刪改與 AI 重產提交 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證，只列待查、不改頁面 |
| gate | `scripts/check_seo_docs.py` 第 17–20 項 | 紀錄都已套用、許可證＝快照、頁首＝主預測等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、每週許可證排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（每週排程會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 正文裡跟許可證事實矛盾、直接刪掉的子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 329 筆紀錄（218 頁；
其中 6 筆因報告在 11 月經 AI 重產、原句已不在頁面，標 resolved_by_regeneration）。
其中 nepafenac、ranibizumab、dantrolene 三頁的原刪句在縮寫「z. B.」處把句子切斷、頁面留下殘句，2026-11-12 依紀錄改成只刪矛盾子句（dantrolene 整句建立在「nur erloschen」錯誤前提上，整句刪），殘句版本留在各筆紀錄的 history。

2026-11-12 正文許可證張數對事實層掃描：meloxicam 正文說 16 張 EMA 集中許可「全部撤銷」，證據包 16 張獸用許可（EMEA/V/C）狀態全是 Authorised，用 3 筆 correct 紀錄更正（`de-lic-20261112-meloxicam-*`）；另 5 頁依事實層與證據包原始狀態更正（fenbendazole、insulin_human 的獸用許可寫成已失效，實際 Authorised；insulin_glargine「6 中 5 有效」→全部 6 張；pertuzumab「3 中 2」→全部 3 張；trastuzumab 刪「目前 1 張有效」），id `de-lic-20261112-*`。

2026-11-12 許可證表格列狀態對事實層（母目錄 check_drug_page.py --row-status）：7 列 EMA 現行許可（Authorised）號碼格標成「(erloschen)」、Natpar 1 列寫「(Status: gültig)」但 EMA 為 Withdrawn，以 8 筆 `de-row-20261112-*` correct 紀錄更正（依證據包原始狀態逐列確認）。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 411 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「Zum Wirkmechanismus liegen in den für diesen Bericht zusammengestellten Daten keine detaillierten Angaben vor.」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `de-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（Deutsch）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：384 頁寫入紀錄（美國仿單 336、ChEMBL 48），27 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 21 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）；ChEMBL 譯文（詞組清單）後補句號 48 筆；同 id 重發，前版 replacement 存 history。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；偵測漏抓的「不可得」句補 21 筆紀錄、1 頁列待查；節錄後面接著 AI 說明「上面描述依據」的句子（會讀成美國仿單的出處）5 筆改成那句在節錄前（原文不改，只換順序）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 28 項 → 0；找到來源 1 頁（1 筆：美國仿單 1、ChEMBL 0），仍查不到的 27 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「Ursprüngliche Indikation: In den lokalen Daten nicht erfasst」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：EMA 集中許可（不含 BfArM 國家許可）。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：acetylsalicylic_acid「Ursprüngliche Indikation: In den lokalen Daten nicht erfasst」→「Zentrale EU-Zulassungen (EMA): 3 (gültig: 3)」；2026-11-19 改了 23 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site DETxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 許可證表與正文張數由程式產生（2026-11-24）

用戶 2026-11-24 決定：每週許可證排程只改得到概覽表的狀態列／張數列，AI 寫在市場段落的自由格式許可證表與正文張數句會跟著 EMA 資料過期、讓 checker 擋整頁；改成程式產生、每週自動同步。
- A. 程式許可證表：`scripts/sync_license_tables.py` 依證據包（tfda.records＝EMA 集中許可，人用；獸用 EMEA/V/C 不列）產生
  「| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |」，狀態照 EMA Medicine status（Authorised→Gültig、Withdrawn→Zurückgezogen、Refused→Abgelehnt…），
  有效在前、最多 20 列（partial 頁加「Angezeigt werden N von M …」）、表後來源句；沒有人用集中許可時只放一句說明。前後 `<!-- licenses:begin -->`／`<!-- licenses:end -->`。
  取代市場段落的第一張許可證表（表頭含 Zulassung），段落沒有表時放在段落開頭；沒有市場段落的頁不加（目前 22 頁，多是 noindex）。產品名、成分、治療領域照 EMA 英文原文，不翻譯。
  快照 `snapshots/de_licenses.json.gz` 另存 rows／total（`scripts/build_license_snapshot.py` 用 rows_of 算）；gate（第 18 項，`src/detxgnn/regulatory/licenses.py`）擋程式區塊≠快照重算、市場段落沒有程式表。
  每週排程由 `scripts/license_adapter.py` 的 `sync_tables`（--bundles，所有頁比對、只寫有變的）重排，PAGE_NOTE 讓 3b 自我檢查接受區塊標記與說明句。
- B. 正文張數改寫：`scripts/rewrite_license_counts.py`＋`src/detxgnn/regulatory/count_prose.py`（移植 Kr／My 的做法，德文句型：「X von Y Zulassungen sind gültig」「N gültige Zulassung(en) (von M)」「Von M … sind N gültig」「Alle N Zulassungen sind gültig」、zwei～zwölf、Beide、eine gültige Zulassung）；
  跨過 1 的改動連名詞單複數與主詞動詞一起改（_agree），判斷不了的（冠詞＋數字、單數「Diese／die einzige Zulassung」、改成 0、alle … gültig 而有效≠總數）不改，`--list`／`--uncertain` 列出；
  有保留、講證據包、相對數、劑型或單方／複方、獸用、其他國家或國家許可、講表格顯示筆數的句子不動，partial 頁與事實總數 0 的頁整頁不動。不寫查核框；gate 第 22 項擋「再跑一次會變」。
- 誰會跑：`scripts/apply_drug_reviews.py`（非 --check）結尾依快照跑 A、B；`scripts/build_license_snapshot.py` 寫完快照再跑一次（`--no-rewrite` 不跑）；sync_notes_to_docs.py 整頁重寫後經 apply 也會跑。
- 2026-11-24 套用：程式表 466 頁（公開頁 464＋noindex 2；公開頁 469 頁中有市場段落的 464 頁全部有程式表：原有 AI 表的 453 頁取代、段落裡沒有表的 11 頁補在段落開頭）；正文張數程式改寫 2 句（insulin_lispro、levodopa「fünf … vier gültig」→ 5 張全部有效）；
  被取代表上錨著的 9 筆 `de-row-20261112-*` 標 superseded（superseded_by programmatic-license-table-2026-11-24）；描述舊表「只列其中幾筆」的 7 句以 `de-lic-20261124-*` 更正（aflibercept、denosumab、emtricitabine、formoterol、pioglitazone、telmisartan、tenofovir_disoproxil）。
  另寫一支更寬的獨立偵測全量掃公開頁：改前 21 句、改後 16 句，剩下的都是事實總數 0 的頁（只有獸用許可或沒有 EMA 集中許可，資料範圍外，X_SCOPE）、把「eine Zulassung」當泛稱或同句另有試驗人數的誤中；checker 全量前後都是 P2 2／P6 1（原有、無關）。
- 已知限制：母目錄 license_refresh 的 checker（3c）在站上 apply_drug_reviews（4b）之前跑，資料變動當週正文張數句若矛盾，該頁仍會先被擋下（Kr／My 同樣）。

## 第二輪：舊錯句與紀錄說明的張數（2026-11-24）

用戶 2026-11-24 第二輪決定（程式許可證表與正文張數改寫上線後，處理程式管不到的舊錯句）：
- 第一輪寬偵測剩的 16 句逐句對照證據包（data-20261116-082556，人用 tfda.records 與獸用 veterinary_records）：多數是事實層 total 0 的頁（只有獸用許可或沒有 EMA 集中許可）。
  另寫一支只看「已失效／撤回／不在市」說法、含 total 0 頁的獨立偵測（全部紀錄都是 Authorised 的頁）全量再掃，加上單方／複方與「war … zugelassen」過去式的掃描，共寫 24 筆 `de-lic-20261124b-*`（21 頁）：
  獸用許可 Authorised 卻寫成「einzige Zulassung erloschen／aufgehoben」「nur erloschene Zulassungen」「nicht mehr zugelassen／nicht im Handel」的（estriol 2、omeprazole、orbifloxacin、tildipirosin、imidacloprid、betamethasone 2、miconazole、tolfenamic_acid 2、clomipramine、carprofen；
  estriol 同頁一句說「im Markt vorhanden (1 von 1 gültig)」、待辦說「einzige Zulassung aufgehoben」，前後矛盾，兩句都依事實更正：人用集中許可 0 張、獸用 Incurin 有效）；
  複方寫成單方（gimeracil＝Teysuno、methionine＝Maapliv 胺基酸混合物）；Refused 寫成「gelöscht」（iloperidone）；有效許可用過去式「war … zugelassen」的 8 句（bupropion、cyclosporine、ibuprofen、ketorolac、midazolam、phenylephrine、serine、glutamic_acid）。
  待辦條目只拿掉錯的前提，建議不動；國家許可（BfArM）不在資料裡，不寫「德國不在市／不再核准」。
- 劑型說法全站掃：證據包沒有劑型欄（EMA medicines output 不含），只能依產品名判斷；全稱說法只有 cyclosporine「aktuell nur Augentropfen」（3 張集中許可都是眼用），成立、不改。
- 紀錄說明樣板（site_config `T["figures"]`）原本寫死「{total} Zulassungen erfasst, davon {valid} gültig」，改成不寫數字、指向概覽表與程式表（`FIGURES_NOTE`）；既有 313 筆紀錄說明同 id 重發，
  另 8 筆更正文字／說明寫死張數或舊表筆數的（meloxicam 3、insulin_glargine、pertuzumab、pioglitazone、trastuzumab、denosumab）改成註明查核日的寫法或指向表格，前版存 history（合計重發 321 筆）。
  trastuzumab、pegfilgrastim 兩筆的錨點是寫死張數的句子（會讓程式改寫跳過那句），改錨到同段沒有張數的句子；tadalafil、tenofovir_alafenamide、aflibercept 三筆錨在整段只有張數句的段落，沒改（那三句目前跟事實一致，事實變了要人工處理）。
- checker 前後 P2 2／P6 1（原有、無關）；gate exit 0；寬偵測剩 14 句，逐句看過都跟事實一致或不是張數句（日期、號碼的數字誤中）。

## 缺市場段落的公開頁補程式表（2026-11-24 第三輪）

用戶 2026-11-24 決定（比照 JpTxGNN 第二輪 `add_section`）：公開頁（非 noindex、非轉址）整頁沒有市場段落、證據包卻有人用集中許可紀錄的，
`scripts/sync_license_tables.py` 的 `add_section` 在「## Zytotoxizität」之前（沒有就安全性、結論、查核紀錄、免責聲明段之前）補「## Marktinformationen Deutschland」與程式表；noindex 頁、沒有人用紀錄的頁不補。
gate（`src/detxgnn/regulatory/licenses.py` 第 5 項）擋「公開頁快照有程式表列卻沒有市場段落」；`PAGE_NOTE`（adapter 用同一份）放行新標題行。
2026-11-24 全量量測 5 頁（docetaxel、doxorubicin、givosiran、lamivudine、latanoprost），補上；正文沒有跟新表矛盾的句子。checker 前後都是 P2 2／P6 1（原有）、gate exit 0。

## EMA 新集中許可依原規則補收（2026-11-25 第五輪）

用戶 2026-11-25 決定（第五輪第 2 條「新許可補收接進每週排程」；DE、FI、NO 三站同一份 EMA medicines report，同一支邏輯逐站放）：證據包的許可是 collectors/defda.py 依 data/processed/drug_mapping.csv（2026-03 EMA 清單逐成分對 DrugBank）收的，
之後 EMA 新核准的集中許可不在 drug_mapping，每週排程只更新既有號碼的狀態，永遠收不進來。
- `scripts/add_current_ema_products.py [--download | --xlsx 檔] [--dry-run] [--report]`：候選＝現行清單裡不在 drug_mapping 的產品號碼、狀態不在 fields.yaml withdrawn_statuses、有 Active substance（＝filter_active_drugs）；
  用同一支 map_fda_drugs_to_drugbank（同一份 drugbank_vocab）對 DrugBank ID，證據包 tfda.drugbank_ids 有交集、號碼不在證據包的補一筆（欄位照收集器 _format，另記 source、added）；
  人用進 records（20 筆上限，超過只記 records_not_stored、算進 total_matches）；獸用（本站 2026-03 基準清單本來就收獸用）進 veterinary_records（不算人用張數，同 license_adapter.preprocess）。只加不刪、可重複執行。
  --download 把現行清單存成 data/raw/ema_medicines_report_current.xlsx（Release 帶著）。`.github/workflows/license-refresh.yml` 在 license_refresh 前以 --download 跑，有補收就照常發新 Release。
- 2026-11-25 第一次跑（清單 2026-11-25，2,765 筆）：不在 drug_mapping 的現行候選 71 筆、對到 DrugBank 30 筆；25 個證據包補 31 筆（records 27、只算張數 1（denosumab）、獸用 3（Credelio Quattro））；第二次跑 0 筆。
  其中 13 筆 EMA 狀態是「Opinion」（CHMP 正面意見、還沒有許可；原規則本來就收、事實層算非有效）：程式表 STATUS_DE 加「Noch nicht zugelassen (positives CHMP-Gutachten)」（與 Opinion under re-examination）。
  量測報告的另 10 筆沒補：Application withdrawn／Refused（照 withdrawn_statuses 不收）、ruxolitinib hemifumarate（mapper 不認 hemifumarate 鹽類，原規則一樣對不到）。
  證據包 local_regulatory 重算 13 個；概覽狀態列／張數列 13 頁、程式表 14 頁由程式同步，正文張數 B 改寫 4 句；data overlay 推 `claude/data-overlay-DETxGNN-emanew`。
- 正文跟新事實矛盾的 4 句以 `de-lic-20261125-*` 更正（filgrastim「Alle sieben … gültig (7 von 7)」、ranibizumab「Alle 7 Zulassungen … gültig」與決策理由「mit 7 gültigen Zulassungen von 7」、ruxolitinib「Beide Zulassungen sind gültig」），
  `de-lic-20261112-pertuzumab-1`（更正文字「waren alle Zulassungen gültig」，Pebrilzo 只有 Opinion）同 id 重發（前版存 history）；更正文字不寫張數。
- 驗證：checker 前後都是 P2 2／P6 1（原有）、row-status 0；gate exit 0；改到的 14 頁（公開 13、noindex 1）逐頁掃許可張數／全稱／唯一字樣，剩下都跟事實一致。

## 正文寫死的許可證狀態改成不寫死（2026-12-01 試點）

用戶 2026-12-01 決定（先試做 DE、ES，再決定其他站）：每週 EMA 資料一改某張許可的狀態，正文寫死狀態的句子（「Alle drei Zulassungen sind gültig」「Die einzige Zulassung ist gültig … im Handel」「1 von 1 Zulassung gültig」）就跟新事實矛盾，checker 擋頁、排程失敗（例 2026-11-30 sodium_oxybate）。程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（母目錄 `.claude/status_claim_sim.py <站> <輸出.json>`）；另寫獨立寬掃（alle／beide／die einzige＋Zulassung＋gültig／erloschen、im Handel、N von M…）逐句讀過。
- 2026-12-01 處理：模擬 182 句、寬掃另 125 句（其中 11 句判定不改：永久撤回、附日期的歷史說法、獸用許可說法）；新紀錄 `de-lic-20261201s-*` 275 筆、既有紀錄同 id 重發 22 筆（前版存 history）、改錨 5 筆。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。順帶更正現在就不成立的句子：pemetrexed「Alle vier … gültig」（3／4）、carprofen、tolfenamic_acid、fenbendazole（有獸用許可、沒有人用集中許可）、ripretinib 模型寫的表（Qinlock 有效）、5 頁重複的「Status in Deutschland | Im Handel」列。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0；full_check.sh DETxGNN 通過。
- 之後新寫或重產的報告若又出現這類句子，會在下一次狀態變動時被擋；重跑 `python3 .claude/status_claim_sim.py <站> <輸出.json>`（母目錄）即可找出。

## 概覽表同義列由程式同步（2026-12-01）

用戶 2026-12-01 決定（30 站量測，有不一致的照 FRTxGNN／ThTxGNN 做法改程式同步）：報告（AI）在概覽表另寫了跟程式狀態列「Marktstatus in Deutschland」、張數列「Anzahl der Zulassungen」同義的列，每週排程的 sync_market_rows 不認，一直停在舊值。
- `scripts/sync_known_rows.py`：「Status in Deutschland」（狀態）、「Anzahl der Genehmigungen」（張數）、「Anzahl der Autorisierungen」（張數），照同頁程式列的值同步（狀態類照狀態列、張數類照張數列）；寫「見上列」的指向寫法、頁上沒有程式列的頁、轉址頁、查核紀錄 claim／replacement／anchor 用到的列不動。`apply_drug_reviews.py`（非 --check）結尾每次跑（sync_notes_to_docs.py、每週排程 4b 都經過）；`check_seo_docs.py` 第 23 項擋兩列不一致。
- 2026-12-01 套用：4 頁（noindex 4 頁）同步，last_modified_at 改 2026-12-01；受查核紀錄保護而沒同步的 0 列；正文沒有因此矛盾的句子，沒有新查核紀錄。「Status in Deutschland」5 列已是指向上列的寫法（2026-12-01 查核紀錄改的），不動。
- 驗證：apply --check 0、gate exit 0、full_check.sh 通過。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：469 個藥中 362 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 15 個）。頁面沒有改。

## 待查清單原適應症交叉驗證 1 項收尾（2026-12-01）

用戶 2026-12-01 指示收掉待查清單非作用機轉的 open 項目：midazolam 的「Epilepsie」是本藥唯一 EMA 集中許可 EMEA/H/C/002267（Buccolam）的治療領域「Epilepsy」，查證正確、頁面不改，標 resolved。
