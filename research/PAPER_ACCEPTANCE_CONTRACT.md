# ARIS Stage 4 — Paper Acceptance Contract (`MOIRAI`)

Every compiled venue package (`papers/acl2027/main.pdf`, `papers/icml2027/main.pdf`, `papers/neurips2027/main.pdf`) MUST pass all 18 machine-verified assertions in `scripts/audit_papers.py` before delivery:

1. **C01 — Physical Isolation**: Each venue directory (`acl2027`, `icml2027`, `neurips2027`) is self-contained with zero symlinks (`find papers/<venue> -type l` returns empty) so each folder zips directly into Overleaf / OpenReview / Softconf.
2. **C02 — Clean Compilation**: `latexmk -pdf -interaction=nonstopmode main.tex` exits with code `0` and produces `main.pdf` in all three venue directories.
3. **C03 — Zero Undefined Citations or References**: Build logs contain zero `Citation ... undefined`, zero `Reference ... undefined`, and zero `??` placeholders in extracted PDF text.
4. **C04 — Venue Page Limits Respected**:
   - `acl2027`: Main body (before `\section*{Limitations}` / References) $\le 8$ pages.
   - `icml2027`: Main body (before `\section*{Impact Statement}` / References) $\le 8$ pages.
   - `neurips2027`: Main body (before References) $\le 9$ pages, and includes `\section*{NeurIPS Paper Checklist}`.
5. **C05 — Abundant Supplementary Material**: Every package includes $\ge 3$ pages of Appendix (`Proofs`, `Limitations & Failure Modes`, `Extended Tables & Implementation Protocol`, `Bilingual Qualitative Transcripts`).
6. **C06 — Exact Title Convention**: Title follows `MOIRAI: Multi-Agent Obligation-Guided Irony-Aware Rollout with Asymmetric Invariant Tracking for Long-Form Story Generation`.
7. **C07 — 6-Sentence Structured Abstract**: Abstract contains exactly 6 sentences covering Challenge, Prior Limitation, Method Overview (`We present MOIRAI...`), Module Mechanics (2 sentences), and Quantitative Results (`Experiments on...`).
8. **C08 — Mentor Section Structure**: Main body contains `Introduction` (5 paragraphs + Teaser Figure 1 + 3 contribution bullets), `Related Work`, `Method` (Problem Formulation + `AESA` + `OCRP` + `ESCC` + `DIVG` + Inference Protocol & Algorithm 1 + Method Figure 2), `Experiments` (`Setup`, `Main Quantitative Comparisons`, `Ablation Study`, `In-Depth Analysis`, `Qualitative Analysis`), and a single-paragraph `Conclusion`.
9. **C09 — Experiment Analytical Cadence**: Each quantitative experiment subsection states verification purpose first, breaks down metrics, uses analytical attribution (`demonstrates`/`highlights` + `attributed to`), and closes with a synthesis takeaway.
10. **C10 — Claim-Data Traceability**: Every headline metric quoted in Abstract, Introduction, and Tables matches `benchmarks/results/paper_numbers.json` with zero `TBD` / `XX` / `TODO` / `DATA_NEEDED` tokens.
11. **C11 — Zero AI-Slop / GPT Watermarks**: Zero occurrences of banned LLM cliché vocabulary (`delve`, `tapestry`, `pivotal`, `testament`, `realm`, `underscore`, `it is worth noting`, `remarkable success`, `in conclusion,`, `furthermore, it is important`, `comprehensive tapestry`, `groundbreaking`, `paradigm shift`).
12. **C12 — Zero Banned Symbols**: Zero checkmarks or cross glyphs (`√`, `✓`, `✔`, `✅`, `×`, `✗`, `✘`, `❌`) and zero shields.io badges in any `.tex` file or figure.
13. **C13 — Pure-White `#FFFFFF` Figures**: `moirai_method.png` and all generated plots have verified `(255, 255, 255)` `#FFFFFF` backgrounds.
14. **C14 — 5-Layer Double-Blind Anonymity**: Zero occurrences of author identities, personal workspace handles, or unmasked personal GitHub URLs in any `.tex`, `.bib`, figure, or compiled `.pdf` text/metadata, and clickable `https://anonymous.4open.science/r/MOIRAI-2027` repository link present.
15. **C15 — Zero Secret / Proxy Endpoint Leakage**: Zero occurrences of API keys or private proxy domains across all paper files.
16. **C16 — 100% Verified Bibliography**: Every `\cite`/`\citet`/`\citep` key resolves to a verified real DBLP publication in `references.bib` with 100% citation utilization and `0` BibTeX warnings.
17. **C17 — Overfull Box Hygiene**: Zero horizontal overflows (`Overfull \hbox = 0`) in `main.log`.
18. **C18 — Visual Page Inspection**: Rendered PNG pages of compiled PDFs inspected visually for float placement, table alignment, and equation legibility.
