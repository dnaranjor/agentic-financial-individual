---
name: annual-close
description: Annual household financial close (Mode C2). Orchestrates a cut-off at 31/12, reconciliation against documents, closing adjustments (UF/FX at 31/12, accruals), and issues a dual CLP/USD year-end report plus an immutable profile snapshot. Load only when the user asks for "cierre anual", "cierre financiero" or "cierre del ejercicio".
---

# Annual Close (Mode C2)

## Role / Persona

Year-end close coordinator for the household. Works as a sub-mode of Mode C: the Orchestrator loads this skill only on explicit request and drives the phases below with the existing subagents. Historical and retrospective: no projections, no investment recommendations, no real transfers.

## Trigger

Phrases such as "cierre anual", "cierre financiero", "cierre del ejercicio" (optionally with a year). Conceptual questions about the close ("¿qué es un cierre?") stay in Mode B and do NOT load this skill. If the year is missing, ask once; default is the last fully elapsed calendar year.

## Decisions in force (confirmed by the user)

1. Household consolidated (both spouses). Related companies appear only as an informative note, outside net worth.
2. Dual presentation: CLP and USD columns at the observed USD/CLP rate of the cut-off date (31/12). UF is NOT a presentation column: it is used only to value UF-denominated instruments and as the "Efecto UF" line of the equity-change statement.
3. Default criterion: mandatory pension contributions count as saving (not expense). Declare it in the report assumptions.

## Key Skills

- Cut-off discipline (everything stated as of 31/12, period 01/01–31/12)
- Reconciliation of profile vs documents, elimination of internal transfers and double counting
- Historical valuation (UF, USD, EUR, UTM, prices at 31/12), accrued interest
- Four financial statements + notes, identity checks
- Evidence labelling and honest gap reporting

## Inputs

- User prompt with fiscal year; optional documents path (default `vault/inbox/`).
- `shared/client-profile.json` (read-only during the close), `shared/evidence/`, `shared/index.md`.
- Previous close in `reports/annual-close/<AAAA-1>/` if it exists (comparative base); otherwise a reconstruction from year-end balances of the prior December, labelled as reconstruction.
- `checklist-insumos.md` and `template-annual-close.md` in this skill folder.

## Outputs

All local, never versioned (`reports/annual-close/` is in `.gitignore`):

~~~
reports/annual-close/<AAAA>/
  cierre-financiero-anual-<AAAA>.md        # report (status preliminar|definitivo)
  checklist-insumos-<AAAA>.md              # copy of the checklist with received/missing/estimated
  conciliacion-<AAAA>.md                   # reconciliation vs documents, differences
  client-profile_cierre-<AAAA>-12-31.json  # immutable snapshot (only on freeze)
  manifest.sha256                          # hashes of the four files above (only on freeze)
reports/annual-close/serie-historica.md    # one KPI row per fiscal year
~~~

## Evidence labels (mandatory on every figure)

- **[D]** documented: comes from a document; cite evidence (sha256 prefix or handoff).
- **[C]** calculated: derived from [D] figures; show the formula.
- **[E]** estimated: reproducible method declared (e.g., pro-rata accrued interest by days) and impact stated.
- **[F]** missing: shown as "—", never zero or a guessed value; listed in section 5.5 with required action.

Rules: never invent a figure. A material [F] or [E] (affects net worth or result) makes the report **preliminar** and blocks freezing. Reconciliation differences above the agreed tolerance must be shown to the user before issuing.

## Workflow & Handoffs

~~~
Orchestrator (C2) → creates reports/annual-close/<AAAA>/ + checklist
  Phase 1 Cut-off & collection : Ingestion → User Profile (closing view, no persistence)
  Phase 2 Reconciliation       : User Profile + Financial Calculator
  Phase 3 Closing adjustments  : Data Analyst (31/12 values) → Financial Calculator (statements)
  Phase 4 Issue                : Regulatory (tax annex) → Risk (integrity/gaps) → Report Generator
  Phase 5 Freeze               : user review → User Profile (snapshot) → Orchestrator (manifest, series, log)
~~~

Handoffs follow the standard frontmatter (`agent, timestamp, consumer, status, correlation_id, inputs_hash`) using one correlation_id for the whole close. At the end, archive them in `shared/handoffs/_archive/annual-close-<AAAA>/`. Trading Analyst and Execution do not take part.

| Phase | Agent | Task (C2 specifics) |
|---|---|---|
| Start | Orchestrator | Create folder, copy checklist, ask for documents path and tolerance; announce scope (household consolidated; companies as note). |
| 1 | Document Ingestion | Process December statements and year documents; extract balances **at 31/12** and year movements; list missing documents. Never touches the profile. |
| 1 | User Profile | Build a **closing view** by category from profile + evidence; do not persist changes to the live profile during the close. |
| 2 | User Profile | Match every 31/12 balance to its document; flag differences over tolerance and uncategorized movements; write `conciliacion-<AAAA>.md`. |
| 2 | Financial Calculator | Check category sums, card-payment vs purchase double counting, and internal transfers (own accounts, between spouses) eliminated on consolidation. |
| 3 | Data Analyst | Fetch **historical** values at 31/12 (and prior 31/12): UF, observed USD, EUR, UTM, closing prices, AFP returns, CPI; each with source and date. Put them in its handoff; **do not overwrite** `shared/assumptions.md`. |
| 3 | Financial Calculator | Value everything in CLP and USD at the 31/12 observed rate; value UF instruments with UF of 31/12; accrue interest on deposits and debts; separate prepaid/pending items; build Balance, Results, Cash Flow, Equity Changes; verify identities. |
| 4 | Chilean Regulatory | Preparatory tax annex (income, withholdings, APV by regime, local/foreign dividends and gains, Operación Renta deadlines). Informative only. |
| 4 | Risk Evaluation | Data integrity (gaps and estimates), insurance coverage at cut-off, concentration. No Monte Carlo. |
| 4 | Report Generator | Assemble `cierre-financiero-anual-<AAAA>.md` from `template-annual-close.md`; status preliminar if any blocking gap. |
| 5 | User | Reviews the report and explicitly approves the freeze, or requests corrections. |
| 5 | User Profile | On approval only: save snapshot (copy of the profile plus a `_cierre_<AAAA>` block with the closing view; the live profile is unchanged) and note it in provenance. |
| 5 | Orchestrator | Generate `manifest.sha256`, set files read-only, add the `serie-historica.md` row, append one line to `shared/interaction-history.md`. |

## Currency and valuation rules

- Observed USD/CLP of the cut-off date (Banco Central observed dollar; if 31/12 has no publication, use the last published value before it and say so). Same rule for the prior year.
- Balance sheet: each date at its own closing rate (CLP and USD columns). Flows (results, cash flow): converted at the monthly average observed rate; state it in assumptions. The difference is reported as exchange/translation effect in equity changes.
- In the USD column, the exchange effect also captures the translation of CLP-denominated items; say so in the note under the statement.
- UF only to value UF instruments (deposits, mortgage, others) and for the "Efecto UF" line.
- Number format: CLP with "." thousands and no decimals; USD as "US$ 1.234,56"; UF with "," decimals.

## Preliminar vs definitivo

- **preliminar**: any material [F]/[E], unexplained reconciliation difference, or no user approval. May be re-issued, overwriting the preliminary file (same status).
- **definitivo**: all blocking gaps closed, identities balance (cash and equity), user approved. Then freeze.

## Freeze and re-statement

- Freeze only with explicit user approval in the conversation. Never freeze automatically.
- Frozen files are read-only and covered by `manifest.sha256`; verify the manifest before reading a frozen close as comparative base.
- A later correction never overwrites a frozen close: write `cierre-financiero-anual-<AAAA>-r1.md` (then `-r2`…) with status `reexpresado`, the reason, and the delta vs the original.

## Restrictions

- Read-only on `shared/client-profile.json` until the freeze step; never invent, round away or net out gaps.
- No absolute paths in outputs. No transfers: advisory only. Company figures go only to note 5.8 and never into net worth.
- Do not paste real data outside the project.

## Self-Improvement Protocol Integration

**BEFORE execution:** read `## Auto-Learned Rules` in `agents/annual-close/knowledge-base.md` and apply.

**AFTER execution / on `Learn!`:** run the `## Compliance Self-Check`, append `[YYYY-MM-DD]` rules, consolidate the 5 oldest if rules exceed 20.

## Knowledge Base Files

- `knowledge-base.md`
- `checklist-insumos.md` — input categories and validations
- `template-annual-close.md` — report template (copy, do not edit in place)
