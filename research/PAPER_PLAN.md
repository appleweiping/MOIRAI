# ARIS Stage 4 — Top-Venue Paper Writing Plan & Mentor Structure Mapping

## 1. Target 2027 Conference Packages (Physically Isolated)

1. **`papers/acl2027/` — ACL 2027 Main Track (Long Paper)**
   - Style: Official two-column `acl.sty` (`[review]` double-blind anonymous submission mode, `\aclfinalcopy` toggle ready) + `acl_natbib.bst`.
   - Page Budget: $\le 8$ pages main text (excluding References and unlimited Appendix; mandatory `Limitations` section placed immediately after Conclusion per ACL ARR rules + expanded Failure Mode taxonomy in Appendix A).
2. **`papers/icml2027/` — ICML 2027 Main Conference**
   - Style: Two-column `icml2027.sty` (adapted cleanly from official ICML style in blind review mode) + `icml2027.bst`.
   - Page Budget: $\le 8$ pages main body + `Impact Statement` + References + comprehensive Theoretical Proofs & Extended Empirical Appendix.
3. **`papers/neurips2027/` — NeurIPS 2027 Main Track**
   - Style: Single-column `neurips_2027.sty` (anonymous submission mode with line numbers) + `abbrvnat`.
   - Page Budget: $\le 9$ pages main body + References + Appendix (Proofs, Extended Benchmarks, Full Prompts, Case Transcripts) + mandatory **NeurIPS Paper Checklist**.

## 2. Strict Mapping to Mentor's Structural Blueprint & Anti-AI Prose Protocol

- **I. Title (`MODEL: MAIN TITLE`)**:
  `MOIRAI: Multi-Agent Obligation-Guided Irony-Aware Rollout with Asymmetric Invariant Tracking for Long-Form Story Generation`
- **II. Abstract (~19 lines in two-column format, exact 6-sentence structure)**:
  - *Sentence 1 (Challenge)*: Pinpoints why long-form story generation breaks down over multi-thousand-word horizons—maintaining causal world invariants, character-specific epistemic boundaries, and planted narrative obligations simultaneously.
  - *Sentence 2 (Prior Work Gap)*: Explains why recent state-tracking and outline-driven agents (`NstAgent`, `DOME`, `StoryWriter`) fail—their flat omniscient states leak unrevealed secrets into limited-POV prose while frozen outlines and unmasked retrieval drop long-range obligations.
  - *Sentence 3 (Approach Overview)*: `We present MOIRAI, a training-free multi-agent narrative engine that couples asymmetric epistemic state tracking with counterfactual obligation-guided rollout and invariant-verified prose synthesis.`
  - *Sentences 4–5 (Module Mechanics)*: Explains how `AESA` replays typed world events to partition character beliefs into authorized horizons vs. masked secrets, how `OCRP` and `ESCC` score $K$ counterfactual chapter branches via logistic obligation hazard and pack POV-safe context under a budgeted submodular objective, and how `DIVG` enforces continuity via static automaton checks and surgical span repair.
  - *Sentence 6 (Empirical Results)*: `Experiments on ConStory-Bench, WritingBench, and bilingual ToM-LongStory across Claude-Sonnet-5 and GPT-5.6-Sol show that MOIRAI reduces instance consistency error density by XX.X%, cuts epistemic perspective leaks to X.X%, and achieves XX.X% debiased pairwise win-or-tie rates over NstAgent.` (Exact verified numbers injected from `benchmarks/results/paper_numbers.json`).
- **III. Index Terms**: Omitted for ACL/ICML/NeurIPS as none of the three require IEEE-style Index Terms.
- **IV. INTRODUCTION (`\section{Introduction}`, 5 compact paragraphs + Figure 1 Teaser)**:
  - *Para 1*: Background & significance of autonomous book-scale narrative generation.
  - *Para 2*: Existing paradigms (`Re3`, `DOC`, `DOME`, `StoryWriter`, `NstAgent`).
  - *Para 3*: Three concrete technical challenges (`(1) Omniscient epistemic leakage`, `(2) Frozen-outline and obligation drift`, `(3) Unmasked retrieval redundancy`), referencing **Figure 1** (top-right / two-column teaser).
  - *Para 4*: Core insight and overview of `MOIRAI` (`AESA`, `OCRP`, `ESCC`, `DIVG`).
  - *Para 5*: Three bulleted contributions (2 methodological/theoretical contributions + 1 comprehensive multi-benchmark empirical & open-system contribution).
- **V. METHOD (`\section{Method}`, Top-Down Overview + Named Module Subsections + Optimization/Inference Protocol)**:
  - `\subsection{Problem Formulation and Overview}` (inputs, outputs, formal state tuple $\mathcal{S}_t = (\mathcal{E}_t, \mathcal{K}_t, \mathcal{F}_t, H_t)$, citing **Figure 2** `moirai_method.png`).
  - `\subsection{Asymmetric Epistemic State Automaton (AESA)}` (replay operator $\Psi$, 4-state tensor $\mathcal{K}_t(a, f)$, POV partition $\Pi_{\text{pov}}$, Proposition 1 on epistemic non-interference, SHA-256 Merkle chain $H_t$).
  - `\subsection{Obligation-Guided Counterfactual Rollout Planner (OCRP)}` (logistic Chekhov hazard $U(h, t)$, target pacing $T^*(t)$, dramatic irony yield $I(\mathcal{K}_t)$, composite scorer $\mathcal{S}(B_k)$).
  - `\subsection{Epistemic-Safe Submodular Context Compiler (ESCC)}` (hard $\mathcal{K}_t^-$ filter, monotone submodular coverage + relevance objective $F_t(S)$, Proposition 2 budgeted greedy guarantee & $\mathcal{O}(L)$ token bound).
  - `\subsection{Dual-Channel Invariant Verification Gate (DIVG) and Inference Protocol}` (Algorithm 1 full training-free inference loop, static automaton checks + cross-model prosecutor + bounded surgical repair $r \le R_{\max}$, frozen vs. active roles, per-chapter complexity).
- **VI. EXPERIMENTS (`\section{Experiments}`, 5 Subsections with Strict Analytical Paragraph Cadence)**:
  - Every analytical subsection opens with: *"To evaluate MOIRAI's capability in [specific capability], we conduct ... which validates ..."` $\to$ metric-by-metric quantitative breakdown $\to$ *"demonstrates / highlights ..."` $\to$ *"This improvement is attributed to [specific MOIRAI module]..."` $\to$ foundational synthesis takeaway.
  - `6.1 Experimental Setup` (3 benchmarks, 6 external baselines, 2 backbones, 8 metrics, judge protocol).
  - `6.2 Main Quantitative Comparisons` (Table 1 `ConStory-Bench` + `WritingBench`; Table 2 Bilingual `ToM-LongStory` EN & ZH).
  - `6.3 Ablation Study` (Table 3 removing `-AESA`, `-OCRP`, `-ESCC`, `-DIVG`).
  - `6.4 In-Depth Analysis` (Figure 3 Multi-Horizon Length Scaling `4K -> 8K -> 14K` & 5-Category CED Breakdown; Figure 4 Hyperparameter Sensitivity over $K, B_{\max}, R_{\max}$, Cross-Family Debiased Pairwise Win-Rates, and $\mathcal{O}(L)$ Cost Analysis).
  - `6.5 Qualitative Analysis` (Concrete trace from `ConStory-Bench` / *The Glass Meridian* showing `DIVG` intercepting an implicit secret leak and surgically repairing only the offending span while preserving literary cadence).
- **VII. CONCLUSION (`\section{Conclusion}`)**:
  - Single compact 5-sentence paragraph: (1) What we proposed & problem solved $\to$ (2) Core mechanism interaction $\to$ (3) Primary empirical validation $\to$ (4) Concrete scope condition $\to$ (5) Direct future research direction.
- **VIII–X. ACKNOWLEDGMENTS (Camera-Ready Conditional Only), VERIFIED REFERENCES, & ABUNDANT SUPPLEMENTARY MATERIAL**:
  - Appendix A: Detailed Limitations, Scope Conditions, and Failure Mode Taxonomy.
  - Appendix B: Formal Proofs of Proposition 1 (Epistemic Non-Interference) and Proposition 2 (Budgeted Submodular Approximation & $\mathcal{O}(L)$ Complexity).
  - Appendix C: Full Benchmark Implementation Details, Judge Prompts, and Extended Per-Category / Per-Backbone Tables.
  - Appendix D: Complete Bilingual Qualitative Case Transcripts (English & Chinese Surgical Diffs + Epistemic Matrix Snapshots).
