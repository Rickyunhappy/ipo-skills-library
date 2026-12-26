# IPO Skills Library — IPO Financial, Legal & Business Agent Skills

> [简体中文](README.md) | **English**

A professional **IPO agent skills library** for investment bankers, securities counsel, accountants, and pre-IPO company teams. It covers prospectus drafting (**financial, legal, and business sections**), due diligence and walkthrough testing, stock-exchange inquiry responses, pre-filing material checks and cross-document consistency verification, and public disclosure retrieval.

The repository contains **34 modular Agent Skills**. Each skill follows the portable `SKILL.md` specification (YAML frontmatter plus structured Markdown instructions) and can be used with **Kimi Work, Claude Code, Codex, OpenCode, WorkBuddy**, or any agent runtime that loads local skill directories.

> **Highlights**
> - **Empirical drafting style**: core writing conventions were distilled from public prospectuses and inquiry responses of **214 A-share IPO issuers** across the SSE Main Board, SZSE Main Board, ChiNext, STAR Market, and Beijing Stock Exchange (BSE).
> - **Balanced financial, legal, and business coverage**: revenue recognition, gross margin bridge analysis, expenses, working capital, cash flow, and share-based payments — alongside shareholding history, nominee shareholding, VAM/gambling agreements, actual-controller determination, non-competition, related-party fairness, independence, industry policy, market sizing, and core technology.
> - **Closed loop from analysis to verification**: drafting templates are paired with due-diligence checklists, verification-procedure language, OCR-assisted walkthrough reconciliation, evidence indexing, pre-filing QC, and fundraising cross-file comparisons.
> - **No mandatory runtime for core rules**: writing and analytical skills are pure instruction sets. Optional Python helper scripts are bundled with selected DD/QC skills and the disclosure downloader.

---

## 1. Repository layout

All skills live under `skills/<skill-name>/SKILL.md` as their single source of truth:

```text
ipo-skills-library/
├─ skills/                        # 34 independent skill folders
│  └─ <skill-name>/
│     ├─ SKILL.md                 # Trigger description, scenarios, drafting/QC rules
│     ├─ scripts/                 # Optional: helper or download scripts
│     └─ references/              # Optional: checklists, templates, reference notes
├─ catalog.json                   # Machine-readable index (category, version, description, tags)
├─ docs/
│  └─ WORKFLOW_GUIDE.md           # Chinese workflow combinations and prompt examples
├─ scripts/
│  └─ validate_skills.py          # Structure and privacy-hygiene validator (read-only)
├─ README.md                      # Full Chinese catalog and usage guide
└─ LICENSE                        # MIT License
```

---

## 2. Skill categories and catalog

### A. Drafting conventions & financial/legal/business paradigms (10)

| Skill | What it covers |
| --- | --- |
| `ipo-filing-writing` | Main entry point for A-share IPO prospectus and inquiry-response drafting (v5 framework based on 214 public filing samples); document skeleton, typography conventions, and routing to sub-skills. |
| `ipo-writing-style-diction` | Professional tone, calibrated wording strength, attribution phrasing, qualification/limitation language, table conventions, and cross-references. |
| `ipo-due-diligence-procedures` | Intermediary verification procedures and conclusions: revenue authenticity, end-customer penetration, confirmation exceptions, fund-flow checks, and regulatory guideline mapping. |
| `ipo-finance-revenue-margin` | Revenue recognition, gross vs. net presentation, overseas sales, volume-price decomposition, two-factor gross-margin bridges, and sensitivity analysis. |
| `ipo-finance-expenses-assets` | Selling/admin/R&D/finance expenses, R&D personnel and material consumption, receivables aging and provisions, inventory obsolescence, VMI/consignment, fixed-asset capitalization, and goodwill impairment. |
| `ipo-finance-cash-equity` | Operating cash-flow reconciliation, net-profit-to-cash divergence, bill discounting/endorsement adjustments, share-based payment fair value and amortization, and government grant classification. |
| `ipo-finance-trends-hot-topics` | Trend-attribution templates and recent regulatory hot topics (post-period performance decline, distributor penetration, pre-IPO dividends, accounting corrections). |
| `ipo-finance-boards-industries` | Board-specific positioning metrics (Main Board, ChiNext, STAR Market, BSE) and financial writing patterns across 11 industries (semiconductors, biotech, auto parts, defense, aviation, consumer, etc.). |
| `ipo-nonfinancial-response` | Non-financial inquiry paradigms: actual-controller/no-controller determination, re-application history, related-party fairness, single-customer dependence, fundraising necessity, VAM cleanup, and military information exemption. |
| `ipo-legal-business-writing` | Dedicated companion for prospectus legal and business sections (issuer background, business & technology, corporate governance & independence, other material matters): nominee shareholding, capital contribution defects, independence, non-competition, IP/asset title, qualifications, industry policy, market share, core technology, customers/suppliers, and 8 industry-specific response frameworks. |

### B. Due diligence & walkthrough verification (8)

| Skill | What it covers |
| --- | --- |
| `dd-checklist-ipo` | Generates comprehensive IPO due-diligence question and document request lists across business, financial, and legal modules. |
| `due-diligence-question-list-assistant` | Breaks broad DD objectives into structured management Q&A sets and interview outlines (business, finance, legal, customers, suppliers). |
| `dd-interview-minutes` | Turns interview transcripts or notes into standardized DD minutes with key facts, open issues, and follow-up actions. |
| `history-verification` | Verifies completeness, legality, and disclosure accuracy of corporate history: capital increases, equity transfers, contribution defects, nominee arrangements, and state-owned/collective asset changes. |
| `equity-structure-analysis` | Ownership look-through, hidden shareholding, special shareholder rights (redemption/preference/VAM), and control stability. |
| `competition-analysis` | Identifies horizontal competition within controlling shareholder/actual-controller groups and designs remediation paths (business injection, divestiture, segmentation). |
| `related-party-transaction-scan` | Scans related-party relationships and transactions for completeness, pricing fairness, commercial substance, and concealed associations. |
| `ipo-walkthrough-testing` | OCR-assisted matching and reconciliation of contracts, delivery notes, waybills, acceptance forms, invoices, and payment vouchers for revenue/procurement walkthrough tests, with difference grading and offline-confidentiality safeguards. |

### C. Exchange inquiry responses & evidence citation (3)

| Skill | What it covers |
| --- | --- |
| `regulatory-inquiry-response-ipo` | Coordinates full inquiry rounds, implementation-letter replies, and listing-committee responses: decomposition, sponsor/lawyer/accountant ownership, and evidence planning. |
| `inquiry-material-citation` | Standardizes citations to working papers and external sources in inquiry responses so every conclusion is traceable by document and page/section. |
| `inquiry-question-classifier` | Classifies exchange inquiries by topic, focus area, risk level, and intermediary responsibility; supports priority and workload planning. |

### D. Pre-filing QC & consistency verification (10)

| Skill | What it covers |
| --- | --- |
| `ipo-material-precheck-assistant` | Comprehensive entry point for pre-filing review of prospectuses, drafts, inquiry responses, and legal opinions, producing prioritized issue lists. |
| `ipo-material-precheck-checklist` | Checks filing completeness against required application document lists and flags missing, unsigned, or outdated documents. |
| `ipo-material-precheck-completeness` | Checks chapter-by-chapter disclosure completeness against statutory content and format standards. |
| `ipo-material-precheck-consistency` | Cross-checks financial figures, shareholding data, and material events across the prospectus, audit report, legal opinion, and inquiry responses. |
| `ipo-material-precheck-investment-project` | Reviews fundraising project compliance, feasibility, filings/EIA approvals, investment estimates, capacity digestion, and disclosure completeness. |
| `ipo-material-precheck-risk-disclosure` | Evaluates risk-factor completeness, specificity, and materiality ranking; flags boilerplate or softened disclosures. |
| `prospectus-chapter-check` | Full-chapter quality review of structure, cross-checks, regulatory references, and formatting consistency. |
| `fundraising-doc-comparison-prospectus` | Compares the use-of-proceeds section against feasibility studies, filings, sponsorship reports, and inquiry replies. |
| `fundraising-doc-comparison-legal-opinion` | Checks consistency between legal-opinion fundraising compliance statements and the prospectus. |
| `fundraising-doc-comparison-inquiry-response` | Checks fundraising answers in inquiry responses against prospectus figures, schedules, capacity, and return projections. |

### E. Project workflow & disclosure retrieval (3)

| Skill | What it covers |
| --- | --- |
| `filing-version-management` | Tracks drafting versions, compares filing iterations, and generates change logs and cross-version consistency checks. |
| `ib-co-signing-summary` | Summarizes internal investment-banking sign-off opinions (project initiation, quality control, internal review) and tracks resolutions. |
| `cninfo-disclosure` | Downloads A-share periodic reports and IPO prospectuses via CNINFO, HKEX filings via HKEXnews, and brokerage research report lists; filters out summaries and corrected duplicates. |

---

## 3. Routing: where to start

- **Drafting or revising general prospectus sections / financial inquiries** → start with `ipo-filing-writing`, then attach the relevant `ipo-finance-*` sub-skill and `ipo-writing-style-diction`.
- **Prospectus legal sections or "Business and Technology" / legal & business inquiries** → start with `ipo-legal-business-writing`, combined with `ipo-filing-writing` and (for non-financial inquiry paradigms) `ipo-nonfinancial-response`.
- **Organizing a full exchange inquiry round** → use `regulatory-inquiry-response-ipo` for workflow and responsibility tracking, and the `ipo-filing-writing` system for body text.
- **Pre-filing quality control** → use `ipo-material-precheck-assistant` as the coordinator and route to the specific precheck or comparison skills above.

---

## 4. Installation

Clone the repository:

```bash
git clone <this-repository-git-url>
cd ipo-skills-library
```

1. **Copy into a skills root (universal)** — copy individual `skills/<skill-name>` folders (the directory containing `SKILL.md`) into your agent client's skills directory, e.g. `<project>/.claude/skills/` or `~/.claude/skills/`. Restart the session or trigger the client's skill reload so the `name` values appear in the skill index.
2. **Point a configurable skill path directly at `skills/`** — clients such as OpenCode that accept extra skill directories can point directly to the cloned `skills/` folder so `git pull` updates all skills in place.

Avoid registering two copies of the same skill name in directories scanned by the same client.

### Optional script dependencies

- Core writing, DD-design, and QC instructions require **no Python packages**.
- Some `scripts/*.py` helpers use `pandas`; the HKEX sub-module in `cninfo-disclosure` uses `playwright`:

  ```bash
  pip install pandas playwright
  playwright install chromium   # only needed for automated HKEX downloads
  ```

### Run the built-in validator

```bash
python scripts/validate_skills.py
```

A clean repository prints `ALL CHECKS PASSED (34 skills validated)`.

---

## 5. Professional use and compliance notice

- **Sample cases are not issuer facts**: named listed companies referenced in drafting patterns come from public filings and illustrate structure and argumentation only. Never copy a peer's figures, customers, or conclusions into an issuer's filing.
- **Verify current rules**: A-share securities regulations and exchange review guidelines evolve. Always confirm article numbers and current official texts on CSRC, exchange, or CNINFO websites before submission.
- **Protect confidential working papers**: IPO source documents are often non-public and subject to client confidentiality. Use local/offline OCR and processing by default; do not upload unapproved working papers to external cloud services.
- **Not a professional opinion**: this library provides drafting paradigms, checklists, and workflow assistance — not legal, audit, or sponsor opinions. Final filing documents must be reviewed and signed off by qualified professionals.

## 6. License

Released under the [MIT License](LICENSE). The `skills/cninfo-disclosure/` directory retains its own MIT `LICENSE.txt`.
