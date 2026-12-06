# ARIS Stage 1 — Literature Survey, Bottleneck Diagnosis & Novelty Verification

## 1. Target Research Problem

**Scaling Long-Form Story Generation under Asymmetric Character Theory-of-Mind and Prospective Narrative Obligations.**

Given a narrative premise $p$ and a target length $L$ spanning $T$ chapters ($L \in [5\text{K}, 20\text{K}+]$ words), an autonomous story engine $\pi_\theta$ must synthesize chapters $C = (c_1, \dots, c_T)$ that simultaneously maximize **narrative consistency** $Q_{\text{con}}(C)$ (zero factual, spatial, mortality, or perspective contradictions), **asymmetric epistemic fidelity** $Q_{\text{tom}}(C)$ (preserving character-specific ignorance, secrets, and false-belief dramatic irony), and **literary craft** $Q_{\text{wq}}(C)$, at strictly **linear generation cost** $\operatorname{Cost}(\pi_\theta, L) = \mathcal{O}(L)$.

## 2. Competitive Landscape (2023–2026 Top-Venue Baselines)

| Method | Venue / Year | Memory Architecture | Planning Mode | Epistemic Isolation | Pre-Commit Verification | Primary Failure Mode at Scale |
| --- | --- | --- | --- | --- | --- | --- |
| **Direct** (LongWriter) | ICLR 2025 | Single context window | Single-pass | None | None | Severe length volatility; early-chapter details drift mid-generation |
| **DOC** (Yang et al.) | ACL 2023 | Recursive outline tree | Static top-down | None | Outline controller | Frozen outline cannot absorb emergent scene facts; unmasked global beats leak secrets |
| **RollSum** (Chang et al.; Wan & Chen) | ICLR 2024 / 2026 | Rewritten free-text summary | Frozen outline | None | Length gate only | Lossy summary rewrites drop minor clues before later payoff chapters |
| **StoryWriter** (Xia et al.) | arXiv 2025 | Event-compressed history | Outline + Event Planner | None | Post-draft reflection | Global event graph exposes omniscient plot twists to limited-POV narrators |
| **DOME** (Wang et al.) | NAACL 2025 | Entity-relation KG triples | Dynamic 5-act outline | None | Triple matching | Superlinear KG maintenance calls; entity retrieval ignores character epistemic boundaries |
| **NstAgent** (Wan & Chen) | arXiv Sep 2026 | Typed 3-tuple $(\mathcal{C}_t, \mathcal{P}_t, \mathcal{F}_t)$ + BM25 | Frozen outline | **None (Single Global State)** | Self-reported `correct` tool | **Omniscient State Leakage**: global $\mathcal{P}_t, \mathcal{F}_t$ injected verbatim into limited-POV prompts; frozen outline blocks counterfactual recovery |

## 3. Core Novelty of MOIRAI

**MOIRAI** (*Multi-agent Obligation-guided Irony-aware Rollout with Asymmetric Invariant tracking*) introduces four coupled innovations absent from NstAgent, DOME, StoryWriter, and DOC:

1. **Asymmetric Epistemic State Automaton (AESA)**: Replaces NstAgent's flat omniscient state with an append-only `WorldEvent` log $\mathcal{E}_t$, a **4-valued Bipartite Belief Tensor** $\mathcal{K}_t: \mathcal{A} \times \Phi \to \{\textsc{Unk}, \textsc{Susp}, \textsc{Wit}, \textsc{Mis}(\tilde{v})\}$ capturing false-belief dramatic irony, and a **POV Projection Operator** $\Pi_{a_{\text{pov}}}(\mathcal{S}_{t-1}) = (\mathcal{K}^+_t, \mathcal{M}_t, \mathcal{K}^-_t)$ that provably strips unrevealed secrets prior to generation.
2. **Obligation-Guided Counterfactual Rollout Planner (OCRP)**: Replaces frozen linear outlines with $K$-branch closed-loop rollouts scored jointly on logistic Chekhov deadline hazard $U(h, t)$, pacing geometry $T^*(t)$, dramatic-irony preservation, and deterministic state-reachability prechecks.
3. **Epistemically-Masked Submodular Context Compiler (ESCC)**: Performs sentence-level $\mathcal{K}^-_t$ secret redaction over lookback memories before optimizing a monotone submodular relevance-coverage-diversity objective under knapsack budget $B_{\max}$, eliminating redundant top-$K$ BM25 chunks.
4. **Dual-Channel Invariant Verification Gate (DIVG)**: Separates literary synthesis (`Clotho`) from adversarial verification (`Atropos`), combining static automaton checks with a cross-role semantic prosecutor and surgical span repair prior to atomic SHA-256 Merkle state commit.
