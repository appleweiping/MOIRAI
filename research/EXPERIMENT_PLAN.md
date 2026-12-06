# ARIS Stage 1.5 — Top-Venue Experimental Plan & Traceability Protocol

## 1. Benchmarks (3 Complementary Suites)

1. **ConStory-Bench (Findings of ACL 2026; Li et al., 2026)**: Stratified multi-genre benchmark prompts from official `prompts_en.jsonl` evaluated via the 5-category, 19-subtype `StoryChecker` judge (`Characterization`, `Factual Detail`, `Narrative Style`, `Timeline & Plot`, `World-Building`), reporting **Subtype CED** ($\downarrow$) and **Instance CED** ($\downarrow$) per $10^4$ words with verbatim quote verification.
2. **WritingBench (NeurIPS 2025; Wu et al., 2025)**: Evaluated using the official cached 5-criterion query-dependent rubrics (`1-2`, `3-4`, `5-6`, `7-8`, `9-10` band descriptors), reporting mean **WB-Score** ($\uparrow$, 1–10 scale).
3. **ToM-LongStory (Bilingual Asymmetric Epistemic & Obligation Suite, EN + ZH)**: 12 multi-chapter mystery, historical, and speculative scenarios containing explicit $\mathcal{K}^-$ secret witnesses, `Misbelieved` false-belief pairs, mid-story mortality/inventory transitions, world-rule constraints, and deadline-bound Chekhov hooks.

## 2. Compared Methods (6 External Baselines + MOIRAI)

All chapter-based methods consume the **exact same frozen initial Story Premise & Chapter Skeleton** per `(backbone, prompt)` pair to isolate memory, planning, and verification effects from initial seed variance:

1. `Direct` (Single-pass long-output generation; Bai et al., ICLR 2025)
2. `DOC` (Detailed Outline Control; Yang et al., ACL 2023)
3. `RollSum` (Iterative rolling summary over frozen outline; Chang et al., ICLR 2024; Wan & Chen, 2026)
4. `StoryWriter` (Multi-agent Outline + Event Planner + Compressed History Writer; Xia et al., 2025)
5. `DOME` (Dynamic hierarchical outline + entity-relation KG triple retrieval; Wang et al., NAACL 2025)
6. `NstAgent` (Typed 3-tuple state $(\mathcal{C}_t, \mathcal{P}_t, \mathcal{F}_t)$ + BM25 search/read lookback; Wan & Chen, Sep 2026)
7. `MOIRAI` (Ours: AESA + OCRP + ESCC + DIVG)

## 3. Backbones & Cross-Family Judges

- **Generation Backbones (2 Distinct Families)**: `Claude-Sonnet-5` and `GPT-5.6-Sol`.
- **Primary & Cross-Family Judges**: `GPT-6.1-Sol` (primary ConStory/WritingBench judge) + `Claude-Opus-5` (cross-family blind position-swapped pairwise judge & judge-agreement audit).

## 4. Planned Experiment Matrix

- **E1 — Main Quantitative Comparison**: All 7 methods $\times$ 2 backbones on ConStory-Bench, WritingBench, and ToM-LongStory (`Subtype CED`, `Instance CED`, `WB-Score`, `EPLR`, `DIR`, `OCS`, `Ctx-Jaccard`).
- **E2 — Fine-Grained Category Breakdown**: 5-category ConStory-Bench CED (`Char`, `Fact`, `Style`, `Time/Plot`, `World`).
- **E3 — Component Ablation Study**: Full MOIRAI vs. `-AESA` (flat global state), `-OCRP` ($K=1$ frozen plan), `-ESCC` (unmasked Top-$K$ BM25), `-DIVG` (no pre-commit verification/repair).
- **E4 — Multi-Scale Length Scaling**: `5K -> 10K -> 20K` words across 5, 10, and 20 chapters (`RollSum`, `StoryWriter`, `NstAgent`, `MOIRAI`).
- **E5 — Hyperparameter & Budget Sensitivity**: Rollout width $K \in \{1, 2, 3, 5\}$, Context budget $B_{\max} \in \{2000, 4000, 6400, 10000\}$ chars, Repair cap $R_{\max} \in \{0, 1, 2, 3\}$.
- **E6 — Debiased Position-Swapped Blind Pairwise Evaluation & Judge Agreement**: `MOIRAI` vs. `NstAgent` judged independently by `GPT-6.1-Sol` and `Claude-Opus-5` under swapped `(A,B)` and `(B,A)` orders.
- **E7 — Efficiency & Linear $\mathcal{O}(L)$ Scaling**: API calls, input/output character/token volume, and wall-clock latency per 10K words.
