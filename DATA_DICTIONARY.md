# Data dictionary / 数据字典

`data/compounds.csv` is a UTF-8 CSV containing one record per unique equiatomic candidate composition. It is a transcription of the six-page bilingual v3.0 PDF, not a new literature adjudication.

| Column | Meaning |
| --- | --- |
| id | Local record identifier, BC-001 through BC-533, in report order |
| tier | Original table T1 through T5 |
| nominal_pair | Original nominal oxidation-state pairing; T5 explicitly nominal |
| source_formula | Formula as displayed in the source cell, without footnote symbols |
| formula | Display formula; CSi standardized to SiC, otherwise retains source empirical 1:1 representation |
| element_1 / element_2 | Element symbols in source formula order |
| pair_key | Alphabetically sorted element symbols for composition deduplication |
| status_as_reported | `isolable`, `detected_or_metastable`, or `unconfirmed`, transcribed from the PDF cell fill |
| source_page | One-based page number in report-v3.0.pdf |
| source_marker | Original footnote marker: ★, †, ‡, *, or blank |
| notes | Short transcription of selected report notes; not independent evidence |

## Reproducibility / 转录复核

The PDF vector-cell backgrounds were matched to the text coordinates of the formula cells. Light green (#DCFCE7), blue (#DBEAFE), and dark green (#166534) map to the three reported categories. Gray cells and same-element pairs were excluded. The candidate sets were independently reconstructed from the five table headers and compared with the extracted element pairs; the four repeated thallium halide entries in T5 and duplicate SiC entry in T4 were excluded.

Validation results: 533 records; 533 unique unordered element pairs; five tier totals of 83, 112, 175, 43 and 120; category totals of 292, 98 and 143; 11 dagger-marked v2.0 updates and 25 double-dagger-marked v3.0 updates. The PDF under original/ is a byte-identical copy of the submitted report. The publication copy only removes outdated duplicate summary/headings; its 533 data cells were re-extracted and checked against the original.

Note: formulas with ★ retain the report's empirical 1:1 formula; the notes field describes the conventional Hg2X2 formula. `status_as_reported` must not be interpreted as an independent finding.


`data/changes-v3.0.csv` records the 25 status changes relative to the v2.0 release CSV, with stable IDs, old/new classifications and report notes. `data/summary.csv` provides per-tier counts and the reported confirmed percentage. These reproduce the supplied report, not new literature verification.
