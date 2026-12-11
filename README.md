# Deep Black

**Governance, financial infrastructure and institutional accountability**

[Research map](00_MASTER_SYSTEMIC_SYNTHESIS.md) · [31 linked records](catalog/README.md) · [File inventory](catalog/files.json) · [Dataset metadata](catalog/dataset.jsonld) · [Replay results](catalog/checks.json) · [Workflow runs](https://github.com/Daothecreator/Deep-Black/actions/workflows/catalog.yml)

Deep Black is a research collection and a working environment for cross-checking public records. Its central question is how to trace a decision from the authority that permits it, through the institutions that finance or implement it, to the records an independent reviewer can inspect.

The collection connects two kinds of work. The numbered dossiers examine how legal authority, corporate ownership, settlement networks and technical infrastructure interact across jurisdictions. Two FY2026 US defense audit packages apply different accounting and oversight models to Agency 097. They preserve tables, source references, SQL schemas, databases and code that readers can run against frozen inputs.

**Author** — [Davyd Kochuhur / Zero Azimuth](https://orcid.org/0009-0001-2102-3821) · **Policy identifier** — `FLA-POL-2026-ZA01` · **Historical index** — `ZAFLA-DEEP-BLACK-OMNI-INDEX-2026`

## Where to begin

| Question | Starting point | What to inspect next |
|---|---|---|
| Which institutions recur across investigations? | [Master synthesis](00_MASTER_SYSTEMIC_SYNTHESIS.md), sections 2 and 4 | Follow the numbered references to the dossiers and compare the underlying pages. |
| Where did a statement originate? | [Source concordance](catalog/README.md) | Compare the page anchor in the text mirror with the original document, then follow its external citation. |
| How are entities and relationships represented? | [289 assertion records](corpus_triplets.jsonl) and [207 entity records](followthemoney_entities.jsonl) | Inspect the predicate, entity identifiers, attribution and source scope before joining records. |
| How do the two audits differ? | [Package comparison](#two-fy2026-audit-models) | Select the correct table namespace before querying a database. |
| Can I reproduce the published tables? | [Offline replay](#offline-replay) | Inspect [checks.json](catalog/checks.json) and compare the output with a specific Git revision. |

## Research architecture

The [historical synthesis](00_MASTER_SYSTEMIC_SYNTHESIS.md) groups recurring mechanisms into six areas. The numbers below refer to **document IDs** in the [concordance](catalog/README.md). CSV prefixes use a separate numbering system.

| Area | IDs | Questions addressed |
|---|---|---|
| Public authority and oversight | 07, 09, 18, 23, 28 | How do constitutional powers, reporting duties, access restrictions and custody procedures affect what an oversight body can review? |
| Ownership, payments and settlement | 01, 03, 08, 12, 19, 22, 24, 27 | How do incorporation, domain registration, collateral, correspondent banking, clearing, custody and enforcement records connect? |
| Corporate and institutional governance | 02, 05, 14, 21, 30 | What can corporate filings, antitrust cases, foundations, policy institutes and public-private forums establish about institutional relationships? |
| Infrastructure and operational dependence | 04, 06, 11, 13, 15, 25 | How do administrative IT, platform payment access, legacy contamination, strategic infrastructure and digital custody affect accountability? |
| Biosecurity oversight | 29, 31 | How are institutional responsibility, regulatory scope and facility classifications documented and revised? |
| History and resource allocation | 10, 16, 26 | How does the author relate historical violence, energy and material availability to economic constraints and distribution? |

IDs **17** and **20** document the license and an earlier repository entry point. The historical index covers 28 PDFs, one DOCX, the license and that README record. The current tree also includes two defense audit PDFs and the associated working files.

### Reading a claim across formats

For example, [dossier 01](01_sovereign_governance_causal_data_room.md) connects corporate formation and domain privacy with collateral and settlement. Its [mirror](01_full.md) carries page markers. The first line of [corpus_triplets.jsonl](corpus_triplets.jsonl) summarizes the mechanism and points to page 1. A reviewer can compare that summary with the [original report](2026_Sovereign_Governance_Causal_Data_Room.pdf) and consult [dossier 22](22_securities_clearing_sifmu_audit.md) for the separate clearing analysis.

A `CORPUS` reference locates material inside the collection. A `LIVE` reference records an external citation supplied by the author. A dossier, mirror and triple derived from the same report count as one source lineage. A shared organization or identifier is a lead for comparison. Establishing control, causation or individual liability requires supporting records for that specific relationship.

[INDEX.json](INDEX.json) and [MANIFEST.sha256](MANIFEST.sha256) describe the November 28, 2026 snapshot at `7c57ed44c88e009a36a5727bb60efac0231c1671`. The index uses historical directory names. The concordance resolves them to files in this checkout. Thirty originals match both recorded digests. [Record 20](20_full.md) documents an unavailable 360-byte README. This page is a later edition.

## Two FY2026 audit models

**Keep the packages separate.** Both archives use `01_budget_treasury_tas.csv` and `11_causal_accountability_graph.csv` with incompatible columns. The root copies belong to the DoW model. Combining root CSVs by number mixes the two models.

| Property | Pentagon full-spectrum package | DoW financial statement package |
|---|---|---|
| Complete inputs | [Pentagon ZIP](Pentagon_FY2026_Full_Spectrum_Forensic_Audit_Package.zip) | [DoW ZIP](dow_fy2026_audit_complete.zip) |
| Narrative | [Report](Pentagon_FY2026_Full_Spectrum_Forensic_Audit.md), [alternate text](pentagon_fy2026_full_spectrum_forensic_audit%20%281%29.md), [PDF](Pentagon%20DOD%20audit%28Dec2026%29.pdf) | [Financial statements and controls PDF](Форензик-Аудит%20Отчётности%20Министерства%20Войны.pdf) |
| Database | [pentagon_fy2026_forensic_worm.db](pentagon_fy2026_forensic_worm.db) | [AUDITS_DB.sqlite](AUDITS_DB.sqlite) |
| 01 | 25 Treasury account rows keyed by `tas_code` | 9 rows keyed by `tas_id`, including an agency aggregate |
| 02–05 | Awards and modifications, contractor identifiers, property and sites, IT controls | Internal control weaknesses, tangible assets, financial systems compliance, procurement |
| 06–09 | Oversight recommendations, enforcement dockets, officials, studies | Off-balance-sheet items, statutory findings, journal vouchers, component opinions |
| 10 | 14 discrepancy records comparing declared and reference amounts | 9 corrective action milestones |
| 11 | 8 chains linking people, documents, accounts, awards, systems, contractors and oversight records | 17 directed relationships across 25 nodes, with citations and impact fields |
| Execution | [Cross-audit script](run_cross_audit_and_verify.py) regenerates 10 and 11 and builds a hash-linked ledger | [Builder](build_11_tables_from_primary_sources.py) produces tables for the [validator](load_and_audit_11_tables.py) and reconciliation view |

**Example of a trace.** In [table 11](11_causal_accountability_graph.csv), edge `EDG-2026-001` links `SYS-2026-001` in [systems](04_it_systems_ffmia_compliance.csv) to `MW-2026-01` in [weaknesses](02_icfr_material_weaknesses.csv). Examine the relation, evidence citation and source URL together. The graph test checks whether directed cycles exist. The causal label comes from the dataset.

**Accounting scope matters.** [Table 01](01_budget_treasury_tas.csv) contains both a consolidated row and individual accounts. A sum over all rows can include overlapping amounts. The [summary](reconciliation_summary.json) reports calculations over the supplied rows. Use the [component matrix](vw_09_master_cross_table_reconciliation.csv) to inspect reporting scope and opinion status before interpreting totals. Keep obligations, balances, estimated exposure and discrepancies separate.

### Source custody and transformations

- [Extraction](extract_dow_fy2026_sources.py) supports network acquisition, PDF parsing with pdfplumber and workbook reading with openpyxl. [Source custody](source_custody_manifest.json) records expected locations and source metadata. Several original documents referenced there are outside the archives.
- The four `usaspending_097_*.json` files hold raw snapshots. The `agency_097_*.json` files and [federal accounts](federal_accounts_097.json) are staged data. Other extracts cover [GAO tables](gao_27_108941_tables.json), [Treasury indicators](tfx_ffmia_fy27_indicators.json), [nine monetary claims](extracted_monetary_claims.csv) and a [header-only TAS extract](extracted_tas_references.csv).
- The builder combines selected JSON fields with values, fallback amounts and classifications written into the Python source. Rebuilding the tables does not independently extract every figure from the cited filings.
- The loader checks identifiers, references, decimal fields and graph order. [SQLite](dow_fy2026_audit_sqlite_schema.sql) and [PostgreSQL](dow_fy2026_audit_schema.sql) define database controls. Triggers restrict updates and deletes within the configured database. A file owner can replace the database. The receipt and hash chain therefore need a separately trusted reference for tamper detection.

## Offline replay

Use Python 3.11 or newer and Git in a complete checkout. The replay uses the standard library and temporary directories. It requires no API keys, network retrieval or PostgreSQL server.

```bash
git clone https://github.com/Daothecreator/Deep-Black.git
cd Deep-Black
python3 -I tools/catalog.py
git diff -- catalog/
```

The [runner](tools/catalog.py) reads tracked paths from Git and hashes their working-tree bytes. It validates the historical originals, parses structured files, checks the two stored SQLite databases and tests both ZIPs. It runs the checkout's Python programs on isolated data copies. The Pentagon comparison covers nine copied inputs and two regenerated outputs. The DoW comparison covers eleven rebuilt CSVs, the reconciliation export, counts and decimal results. A failed required comparison stops publication.

**Avoid running the legacy scripts at repository root.** The [Makefile](Makefile) expects the layout inside the DoW ZIP. Its clean target removes the database. The Pentagon program overwrites tables 10 and 11 and recreates its database. Use a disposable extracted package for manual work. The optional PostgreSQL loader uses psycopg and `DOW_AUDIT_PG_DSN`. Offline replay removes that variable.

### Known integrity exceptions

The Pentagon archive's [original checksum list](SHA256SUMS.txt) includes missing SQLite `-wal` and `-shm` files. Its stored database also differs from the listed digest. [Current checks](catalog/checks.json) disclose those exceptions separately from CSV agreement. SQLite structural integrity alone cannot establish the original database's byte identity. Retain the [Pentagon receipt](verification_receipt.json), [grounding receipt](grounding_audit_receipt.json) and [DoW summary](reconciliation_summary.json) as records of earlier runs. Timestamps and ledger tips can change across runs.

## Automatic indexing and distribution

The [catalog workflow](.github/workflows/catalog.yml) runs on pushes to main, Mondays at 08:17 UTC and manual dispatch on main. After a successful replay it commits only changed catalog outputs. This requires GitHub Actions and permission for the workflow to push to main. [CodeQL](.github/workflows/codeql.yml) handles code scanning separately.

| Public endpoint | Consumer use |
|---|---|
| [Schema.org Dataset JSON-LD](https://raw.githubusercontent.com/Daothecreator/Deep-Black/main/catalog/dataset.jsonld) | Discover the creator, license, subjects and downloadable distributions. |
| [Inventory JSON](https://raw.githubusercontent.com/Daothecreator/Deep-Black/main/catalog/files.json) | Read paths, raw URLs, byte sizes, SHA-256, corpus IDs and CSV columns or record counts where applicable. The four generated outputs exclude themselves. |
| [Replay JSON](https://raw.githubusercontent.com/Daothecreator/Deep-Black/main/catalog/checks.json) | Check table agreement, graph size and checksum exceptions. |
| [Commit feed](https://github.com/Daothecreator/Deep-Black/commits/main.atom) | Subscribe to updates. For stable citations replace the branch in raw URLs with the chosen full commit SHA. |

The historical discovery bundle includes [Croissant](croissant_metadata.json), [provenance JSON-LD](prov_knowledge_graph.jsonld), [short](llms.txt) and [extended](llms-full.txt) machine reading guides, [DocumentCloud annotations](documentcloud_annotations.json) and [Wikidata statements](wikidata_quickstatements.qs). Publication records include [Zenodo](zenodo_datacite.json), [ORCID](orcid_works.json), [OSF and SSRN](osf_and_ssrn_manifest.json), [Software Heritage and Internet Archive](software_heritage_and_ia.json). The [sitemap](sitemap_omnibus.xml) and [IndexNow payload](indexnow_payload.json) reference an external domain. The workflow publishes on GitHub only. These files do not establish acceptance by external registries or search engines.

## Citation and reuse

Cite **Kochuhur, Davyd (Zero Azimuth). Deep Black.** Include the Git commit, file path, page or row identifier and digest. [CITATION.cff](CITATION.cff) records the earlier dataset version and six related Zenodo identifiers. Select a DOI only after matching the deposited work to the material cited. The repository includes the [GNU GPL v3 text](LICENSE). Check the terms of third-party material separately.
