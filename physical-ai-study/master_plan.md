# Stage 1 — Master Plan

**Working title:** *Physical AI: From Perception to Action in the Real World — A Tutorial Survey for Software Developers, with a Focus on Smart Environments*

- Status: draft v0.1 for approval (2026-11-21)
- Layout: A4, single column, 11 pt serif body, IEEE numeric citations
- Target length: **~92 pages** (allowed range 60–100). The budget is below. Depth wins over padding: if a chapter needs fewer pages, it gets fewer.
- Annex A: **discarded** (author decision, see `audit.md` §10)

---

## 0. Production approach (proposed)

| Item | Proposal |
|---|---|
| Source format | One Markdown file per chapter in `chapters/` (Pandoc Markdown + LaTeX math) |
| Build | Pandoc → .docx with a custom `reference.docx` (A4, heading styles, caption styles). `pandoc-crossref` numbers equations (n.m), figures, tables, and algorithms. Equations become native Word (OMML) equations. |
| Figures | Python scripts in `figures/src/` (matplotlib; Graphviz if the `dot` binary is available, otherwise matplotlib-drawn diagrams). Each figure is exported to `figures/out/*.png` (300 dpi) and `*.svg`. |
| Palette | Okabe–Ito colour-blind-safe palette + hatching/line styles so figures stay readable in grayscale; one font family (DejaVu Sans or Source Sans) in all figures |
| Code | Short fenced Python sketches. Any snippet presented as runnable is tested in `code/` and labeled "tested"; everything else is labeled "illustrative". |
| Versioning | `physical_ai_v0.1.docx`, `v0.2`, …; the original `TQ Physical Ai.docx` is never modified |
| Review loop | Each Stage-3 round delivers `chapters/NN-*.md` + a rendered `drafts/chNN_vX.docx` |

> To confirm in Stage 2: whether `pandoc`, `pandoc-crossref`, and Graphviz `dot` can be installed on this machine. Fallback: python-docx generation with OMML equations built by a converter. That fallback is more work and gives less elegant equation numbering.

---

## 1. Document skeleton and page budget

| Part | Pages |
|---|---|
| Front matter: title, structured abstract, keywords, TOC, list of figures/tables/algorithms, notation | 5 |
| 1 Introduction | 3 |
| 2 Foundations | 6 |
| 3 Perception, State Estimation and Sensor Fusion | 8 |
| 4 Prediction and World Models | 6 |
| 5 Vision-Language-Action Models | 7 |
| 6 Learning for Control | 6 |
| 7 Control, Planning and Systems Engineering | 6 |
| 8 Simulation, Digital Twins and Sim-to-Real | 6 |
| **9 Smart Environments (main focus)** | **12** |
| 10 Safety, Security, Governance and Regulation | 7 |
| 11 Evaluation and Benchmarks | 4 |
| 12 Industrial Case Studies (course-reported) | 3 |
| 13 Limitations, Open Problems and Research Directions | 3 |
| 14 Learning Path and Practical Labs | 5 |
| 15 Conclusion | 1 |
| Glossary | 3 |
| References (~90–110 entries) | 5 |
| **Total** | **≈ 92** |

Every chapter follows a fixed frame: **Learning objectives → body → Key takeaways → Common pitfalls → Review questions (5–8, with short answers) → Suggested readings.** Callout boxes are used sparingly and are of three kinds only: *Practical note for developers*, *Common pitfall*, and *Open question*.

---

## 2. Table of contents (3 levels) with learning objectives and planned assets

Legend: **F** = figure, **T** = table, **E** = numbered equation(s), **A** = algorithm/pseudocode, **C** = code sketch. "←" marks where content of the original document is preserved (original section number).

### Front matter
- Title page; structured abstract (Context, Objective, Scope, Content, Intended use); keywords
- Table of contents; list of figures; list of tables; list of algorithms
- **Notation** (see §4 of this plan)

### 1 Introduction (3 pp.)
- 1.1 Motivation: AI leaves the chat window ← orig. 1.1
- 1.2 An uneven, quiet adoption ← orig. 1.2 (ChatGPT figure cited as a third-party estimate; Gibson quote hedged)
- 1.3 Scope and the central thesis (perception + prediction over embodiment, labeled as the course's thesis) ← orig. 1.1
- 1.4 Questions this document answers ← orig. 1.3
- 1.5 Nature of this document: a tutorial survey with **no original experiments**; contribution statement (synthesis, formalization, pedagogy)
- 1.6 How to read this document (reading paths for developers: "systems-first", "ML-first", "smart-environments-first")

Objectives: state the scope; distinguish established results, empirical findings, vendor claims, and open questions; choose a reading path.
Assets: **F1.1** reading-path map; **T1.1** evidence-level labels used throughout (Established / Empirical / Vendor-or-course claim / Open).

### 2 Foundations (6 pp.)
- 2.1 Terms and boundaries
  - 2.1.1 Physical AI, embodied AI, classical robotics ← orig. 2.3, T3
  - 2.1.2 Cyber-physical systems and ambient intelligence
  - 2.1.3 A taxonomy of embodiments ← orig. 5, T7 (incl. humanoids ← orig. 5.1)
- 2.2 A short history and timeline (cybernetics → Shakey → industrial robots → probabilistic robotics → deep RL → foundation models)
- 2.3 Why now ← orig. 2.2, T2
- 2.4 Formalization
  - 2.4.1 Markov decision processes
  - 2.4.2 Partially observable MDPs and belief states
  - 2.4.3 The sense–predict–decide–act–learn loop as a closed loop ← orig. 2.1, T1
  - 2.4.4 Time: sampling rates, latency, jitter, and stability margins
- 2.5 The three knowledge layers and the three domains (course framework, mapped to the formalism) ← orig. 3.6 T5, 4.1 T6
- 2.6 Two modes of learning: observational and experiential ← orig. 3.6

Objectives: define the terms precisely; write a robot or smart room as a POMDP; reason about latency and loop rate; place the course framework inside the formalism.
Assets: **F2.1** timeline of the field; **F2.2** landscape/taxonomy diagram (embodiments × capability layers); **F2.3** formal closed loop with rates and delays; **T2.1** terms comparison (extends orig. T3); **T2.2** classical vs foundation-model robotics (orig. T2); **T2.3** embodiment forms (orig. T7, with sources); **T2.4** loop stages (orig. T1 + formal symbol per stage); **E2.1–2.6** MDP tuple, return, Bellman equation, POMDP tuple, belief update, delay-induced phase lag; **A2.1** generic sense–act loop with deadlines; **C2.1** loop skeleton in Python.

### 3 Perception, State Estimation and Sensor Fusion (8 pp.)
- 3.1 "Sensors first, motors last" ← orig. 3.1 (fire-hose and robot-vacuum examples kept)
- 3.2 Sensor modalities
  - 3.2.1 Proprioceptive: encoders, IMU, force/torque, tactile
  - 3.2.2 Exteroceptive: RGB, depth, LiDAR, radar, thermal, microphones
  - 3.2.3 Infrastructure sensing for smart environments: multi-camera networks, occupancy, RFID/UWB, mmWave, IoT
- 3.3 Geometry and time
  - 3.3.1 Pinhole model, lens distortion, intrinsics
  - 3.3.2 Extrinsics and calibration (camera–camera, camera–LiDAR, hand–eye)
  - 3.3.3 Time synchronization (hardware triggering, PTP, timestamp interpolation)
- 3.4 Probabilistic state estimation
  - 3.4.1 The Bayes filter
  - 3.4.2 Kalman filter (full derivation + worked numeric example)
  - 3.4.3 EKF and UKF
  - 3.4.4 Particle filters
- 3.5 Sensor fusion architectures
  - 3.5.1 Early, mid, and late fusion
  - 3.5.2 Bird's-eye-view and occupancy representations; LiDAR–camera fusion
  - 3.5.3 Multi-object, multi-camera tracking and re-identification
- 3.6 Localization and mapping: SLAM, pose graphs, visual–inertial odometry
- 3.7 Learned perception: vision foundation models (CLIP, SigLIP, DINOv2, SAM) and 3D representations (point clouds, NeRF, 3D Gaussian Splatting)
- 3.8 Uncertainty: calibration, covariance consistency, out-of-distribution detection

Objectives: project a 3D point to pixels; derive and run a KF by hand; choose a fusion level for a use case; explain why multi-camera Re-ID is hard; quantify and check uncertainty.
Assets: **F3.1** sensor fusion pipeline (raw → sync → calibrate → estimate → world state); **F3.2** pinhole geometry; **F3.3** KF worked-example plot (truth vs measurement vs estimate ± 2σ); **F3.4** early/mid/late fusion; **F3.5** pose graph; **T3.1** modality comparison (range, rate, cost, failure modes, privacy impact); **T3.2** filter comparison; **T3.3** vision foundation models (sources); **E3.1–3.18** projection, distortion, Bayes filter, KF predict/update and gain derivation, EKF Jacobians, UKF sigma points, PF weights, pose-graph least squares, ECE; **A3.1** Bayes filter; **A3.2** KF; **A3.3** particle filter; **C3.1** tested 1-D KF; **C3.2** tested pinhole projection.

### 4 Prediction and World Models (6 pp.)
- 4.1 Why prediction is a distinct capability ← orig. 3.2 (glass-at-table-edge and bicycle-on-car examples)
- 4.2 Formal definition: latent dynamics, observation model, reward model; three senses of "world model" (learned dynamics / video generators / digital twins)
- 4.3 Latent-dynamics world models
  - 4.3.1 World Models (Ha & Schmidhuber) ← orig. 3.2
  - 4.3.2 PlaNet and the RSSM
  - 4.3.3 Dreamer family: ELBO and imagination-based actor–critic
  - 4.3.4 Joint-embedding predictive architectures (JEPA, V-JEPA)
- 4.4 Generative video and interactive world models
  - 4.4.1 Diffusion and autoregressive video models
  - 4.4.2 Genie and action-conditioned generation
  - 4.4.3 World foundation models: Cosmos ← orig. 3.2, T4
- 4.5 Agent trajectory prediction (social pooling, transformers, diffusion)
- 4.6 Evaluating world models: are video generators world models? ← orig. 3.3 (kept, with counter-evidence)

Objectives: write and derive the RSSM ELBO; explain imagination training; separate generative fidelity from physical correctness; read WM evaluations critically.
Assets: **F4.1** world-model architecture (encoder → latent dynamics → decoder/reward → planner/actor); **F4.2** RSSM unrolled graph; **T4.1** world-model families (objective, conditioning, uses, sources); **T4.2** documented failure modes; **E4.1–4.10** generative model, RSSM components, ELBO derivation, KL balancing, λ-returns, JEPA objective, ADE/FDE; **A4.1** Dreamer training loop; **A4.2** MPC with CEM in latent space (PlaNet).

### 5 Vision-Language-Action Models (7 pp.)
- 5.1 From one-task robots to generalist policies ← orig. 3.4
- 5.2 Lineage
  - 5.2.1 Language-conditioned planning: SayCan, PaLM-E
  - 5.2.2 Robotics transformers: RT-1, RT-2, RT-X ← orig. T4
  - 5.2.3 Open models: Octo, OpenVLA ← orig. T4
  - 5.2.4 Flow-based and hierarchical: π0, π0.5, Gemini Robotics, GR00T N1 (+ later work verified in Stage 2) ← orig. T4
- 5.3 Action representations
  - 5.3.1 Discretization/binning and frequency-space tokenizers (FAST)
  - 5.3.2 Continuous heads and action chunking (ACT)
  - 5.3.3 Diffusion policy (DDPM objective)
  - 5.3.4 Flow matching (conditional flow-matching derivation)
- 5.4 Architectures: backbones, vision encoders, cross-embodiment, System 1 / System 2 hierarchies
- 5.5 Data: teleoperation, egocentric human video, simulation, synthetic data; Open X-Embodiment, DROID; scaling bottlenecks ← orig. 3.5
- 5.6 Efficient adaptation and deployment: LoRA, quantization, distillation; latency vs control-frequency budgets
- 5.7 How to read a robot demo: scripted, teleoperated, or generalizing? ← orig. 5.1

Objectives: explain each action representation and its trade-off; derive the flow-matching loss; compute a latency budget for a VLA at a given control rate; compare VLAs with a sourced table.
Assets: **F5.1** VLA variants (token head vs diffusion/flow head); **F5.2** System 1 / System 2 hierarchy; **F5.3** action-chunk timing diagram; **F5.4** chart of real published benchmark numbers (e.g., LIBERO success rates as reported by the authors, with source per bar); **T5.1** VLA comparison (params, data, action head, hardware, benchmarks, sources); **T5.2** robot datasets (size, embodiments, modality); **E5.1–5.12** binning, autoregressive likelihood, DDPM forward/reverse and loss, conditional flow-matching path and loss, ODE integration, LoRA update, quantization error; **A5.1** chunked inference with temporal ensembling; **A5.2** flow-matching sampling; **C5.1** LoRA-wrapped linear layer (tested); **C5.2** uniform action binning (tested).

### 6 Learning for Control (6 pp.)
- 6.1 Imitation learning: behavior cloning, covariate shift, DAgger
- 6.2 Inverse RL and adversarial imitation
- 6.3 Reinforcement learning
  - 6.3.1 Policy-gradient theorem (derivation)
  - 6.3.2 PPO
  - 6.3.3 SAC and maximum-entropy RL
  - 6.3.4 Offline RL and conservatism
- 6.4 RL fine-tuning of large policies and VLAs
- 6.5 Reward design and reward hacking
- 6.6 Safe RL: constrained MDPs, control barrier functions, shielding

Objectives: derive REINFORCE and the PPO clipped objective; explain the compounding error of BC (O(T²ε)); write a CMDP Lagrangian; state the CBF condition.
Assets: **F6.1** BC compounding-error illustration; **F6.2** safety filter (shield/CBF) block diagram; **T6.1** method comparison (data, online/offline, safety, sample efficiency); **E6.1–6.14** BC loss, error bound, policy-gradient derivation, baseline/advantage, GAE, PPO clip, SAC objective, CQL regularizer, CMDP and Lagrangian, CBF inequality and QP; **A6.1** DAgger; **A6.2** PPO; **C6.1** REINFORCE on a toy problem (tested).

### 7 Control, Planning and Systems Engineering (6 pp.)
- 7.1 Kinematics and dynamics essentials (forward/inverse kinematics, Jacobian, manipulator equation)
- 7.2 Feedback control: PID, LQR, MPC, impedance control
- 7.3 Motion planning: sampling-based (PRM, RRT, RRT*) and trajectory optimization
- 7.4 The software stack for a back-end developer
  - 7.4.1 ROS 2: nodes, topics, services, actions, QoS, DDS
  - 7.4.2 Real-time constraints and executors; deterministic loops
  - 7.4.3 Edge vs cloud; latency budgets; message formats
  - 7.4.4 Observability: logging, tracing, bag files, metrics
  - 7.4.5 Deployment on edge GPUs and MLOps for physical systems (model registry, shadow mode, canary, rollback)

Objectives: design a PID/LQR loop and know when MPC is needed; map back-end concepts (pub/sub, SLAs, tracing, canary) to ROS 2 and robotics; produce an end-to-end latency budget.
Assets: **F7.1** layered robot software stack (HW → drivers → ROS 2/DDS → perception/planning/control → policy → fleet/cloud); **F7.2** end-to-end latency budget (stacked bar, illustrative and labeled as such); **F7.3** MPC receding horizon; **T7.1** ROS 2 QoS profiles and when to use them; **T7.2** "back-end concept → robotics equivalent" mapping; **T7.3** MLOps for physical systems vs web MLOps; **E7.1–7.10** FK, Jacobian, manipulator dynamics, PID, LQR cost and Riccati, MPC problem, impedance law; **A7.1** RRT; **A7.2** MPC loop; **C7.1** discrete PID (tested); **C7.2** minimal ROS 2 publisher/subscriber with QoS (illustrative).

### 8 Simulation, Digital Twins and Sim-to-Real (6 pp.)
- 8.1 Why simulate: time, cost, safety, agility ← orig. 4.2
- 8.2 Physics engines and simulators: MuJoCo, Isaac Sim/Isaac Lab, Gazebo, PyBullet, Genesis, ManiSkill/SAPIEN (current state verified in Stage 2)
- 8.3 Digital twin architecture
  - 8.3.1 Definitions and maturity levels
  - 8.3.2 Data ingestion, state synchronization, and staleness bounds ← orig. 4.3 (the "no lag" claim corrected)
  - 8.3.3 OpenUSD scene description and co-simulation (FMI)
  - 8.3.4 Real-to-sim reconstruction (terminology note) ← orig. 4.3
- 8.4 The reality gap ← orig. 4.4
  - 8.4.1 System identification
  - 8.4.2 Domain randomization (formalized as optimization over a distribution of simulators) ← orig. 4.4 (Tobin example)
  - 8.4.3 Domain adaptation; RMA and adaptive policies
  - 8.4.4 Sim-to-real evaluation protocols
- 8.5 Synthetic data generation pipelines

Objectives: choose a simulator for a task; specify twin synchronization requirements; derive DR as robust expected-risk minimization; design a sim-to-real evaluation.
Assets: **F8.1** sim-to-real pipeline with domain randomization; **F8.2** digital twin data-flow diagram; **T8.1** simulator comparison (license, physics, rendering, GPU parallelism, ROS integration); **T8.2** twin maturity levels; **E8.1–8.6** DR objective, SysID least squares, RMA encoder/adaptation; **A8.1** domain-randomized training loop; **C8.1** randomization config as code (tested).

### 9 Smart Environments — main focus (12 pp.)
- 9.1 From robots to rooms: environments that think ← orig. 2.4 (messy-handoff heuristic kept)
- 9.2 Definitions and taxonomy: ambient intelligence, smart buildings, factories, warehouses, hospitals/ORs, cashierless retail, smart cities
- 9.3 A reference architecture
  - 9.3.1 Sensing, edge, and streaming/data layers
  - 9.3.2 Digital twin and state layer
  - 9.3.3 Reasoning layer: world models, VLMs, agents
  - 9.3.4 Actuation, human interface, and governance layers
- 9.4 Multi-agent orchestration ← orig. 7.1 (kitchen analogy)
  - 9.4.1 Coordination patterns: centralized, decentralized, market-based
  - 9.4.2 Multi-robot task allocation and scheduling (formal MRTA problem)
  - 9.4.3 Fleet management
- 9.5 Event-driven data engineering
  - 9.5.1 Streaming logs, event time vs processing time, exactly-once semantics
  - 9.5.2 Time-series and spatial data; data contracts
  - 9.5.3 Interoperability standards: OPC UA, MQTT, ROS 2, OpenUSD, VDA 5050, HL7 FHIR
- 9.6 Human-aware behavior: privacy-preserving sensing, activity recognition, trust, explainability
- 9.7 Scaling: horizontal vs vertical ← orig. 7.2, T9
- 9.8 Worked design exercise A (HYPOTHETICAL): operating-room scheduling and logistics
- 9.9 Worked design exercise B (HYPOTHETICAL): warehouse digital twin
  - each with requirements, architecture, data flows, failure modes, KPIs

Objectives: decompose any smart environment into the reference layers; select coordination and allocation schemes; design event schemas and data contracts; run an end-to-end design with failure modes and KPIs.
Assets: **F9.1** layered reference architecture; **F9.2** coordination patterns; **F9.3** event flow (event time / watermark illustration); **F9.4** OR exercise architecture + sequence diagram; **F9.5** warehouse-twin architecture; **T9.1** taxonomy of smart environments (sensing, actuation, key risks, standards); **T9.2** interoperability standards (scope, transport, data model, governing body); **T9.3** coordination pattern trade-offs; **T9.4/T9.5** requirements, failure modes (FMEA-style), and KPIs for each exercise; **T9.6** horizontal vs vertical scaling (orig. T9); **E9.1–9.6** MRTA assignment ILP, Hungarian/auction bid, schedule makespan, queueing (Little's law), occupancy estimation; **A9.1** sequential single-item auction; **A9.2** twin state reconciliation with staleness bound; **C9.1** event schema + data contract example (tested JSON Schema validation); **C9.2** minimal stream processor sketch (tested, in-memory).

### 10 Safety, Security, Governance and Regulation (7 pp.)
- 10.1 Why risks change nature in the physical world ← orig. 8.1, T10
- 10.2 Hazard analysis: HARA, FMEA, STPA; safety cases (GSN)
- 10.3 Runtime assurance: monitors, simplex architecture, safe fallback
- 10.4 Standards landscape: ISO 10218, ISO/TS 15066, ISO 13482, IEC 61508, ISO 26262, ISO 21448 (SOTIF), IEC 62443, ISO/IEC 42001, NIST AI RMF ← orig. 8.3
- 10.5 Regulation (status as of the check date): EU AI Act, EU Machinery Regulation, Brazil's LGPD and AI bill
- 10.6 Cybersecurity of cyber-physical systems: STRIDE, IT/OT segmentation, adversarial attacks on perception and VLAs, supply chain
- 10.7 The governance model, formalized ← orig. 8.2, T11
  - 10.7.1 Principles: decision rights, evidence gates, override, rollback
  - 10.7.2 Four control modes as a state machine
  - 10.7.3 Mapping to NIST AI RMF functions and to runtime assurance

Objectives: run a lightweight STPA; pick the applicable standards for a use case; describe regulatory status with dates; implement the governance model as an explicit state machine with auditable transitions.
Assets: **F10.1** governance model (4 control modes as a state machine); **F10.2** standards map (domain × lifecycle); **F10.3** STPA control structure for a cobot cell; **T10.1** risks (orig. T10 + standards/sources column); **T10.2** standards summary (scope, edition/year, normative status); **T10.3** regulation status table (date checked, source); **T10.4** STRIDE applied to a smart-environment stack; **T10.5** governance modes (orig. T11 + triggers/evidence); **E10.1–10.3** risk = severity × probability (as used in HARA), simplex switching condition; **A10.1** runtime monitor with escalation and stop-and-roll-back; **C10.1** governance state machine (tested).

### 11 Evaluation and Benchmarks (4 pp.)
- 11.1 Manipulation and embodied benchmarks: LIBERO, CALVIN, SimplerEnv, Meta-World, RLBench, ManiSkill, BEHAVIOR
- 11.2 Perception/tracking benchmarks for smart environments (e.g., MOTChallenge; multi-camera tracking datasets)
- 11.3 Metrics and statistical rigor: success rate, confidence intervals, seeds, IQM
- 11.4 The sim-vs-real gap in evaluation; cherry-picked demos; reading a robotics paper critically (checklist)

Objectives: compute a Wilson interval for a success rate; know what each benchmark measures; apply a critical-reading checklist.
Assets: **F11.1** published benchmark comparison chart (real numbers only; source per data point); **T11.1** benchmark summary; **T11.2** critical-reading checklist; **E11.1–11.3** success rate, Wilson interval, IQM; **C11.1** Wilson interval (tested).

### 12 Industrial Case Studies (course-reported) (3 pp.)
- 12.1 Method and evidence labels ← orig. 6 intro
- 12.2 KION; 12.3 Schaeffler; 12.4 Belden; 12.5 Unilever ← orig. T8
- 12.6 Cross-case patterns ← orig. 6 (four common patterns)

Objectives: separate reported outcomes from verified ones; extract reusable patterns.
Assets: **T12.1** orig. T8 extended with "independent corroboration" and "evidence level" columns.

### 13 Limitations, Open Problems and Research Directions (3 pp.)
- 13.1 Technical: world models, data scarcity, long-horizon tasks, dexterity, reality gap, generalization ← orig. T12
- 13.2 Assurance: safety guarantees for learned policies, accountability ← orig. T12
- 13.3 Economic and human: cost, energy, pilot-to-scale, workforce and acceptance ← orig. 9, T12
- 13.4 Research directions

Assets: **T13.1** limitations (orig. T12 rewritten with external evidence for every row).

### 14 Learning Path and Practical Labs (5 pp.)
- 14.1 Prerequisites and study plan with estimated hours ← orig. 11, T13
- 14.2 Labs (goal, setup, steps, expected outputs, pitfalls; none claimed as executed)
  - Lab 1: Fine-tune OpenVLA with LoRA ← orig. 11.1
  - Lab 2: Explore Open X-Embodiment data formats ← orig. 11.1
  - Lab 3: Implement a small world model ("dreaming") ← orig. 11.1
  - Lab 4: Domain randomization for a synthetic detector ← orig. 11.1
  - Lab 5: Mini digital twin with a streaming pipeline (new; smart-environments focus)
  - Lab 6: Map your domain's messiest handoffs ← orig. 11.1
- 14.3 Signals to track adoption ← orig. 11.2
- 14.4 Alignment with the `roadmap-physical-ai` phases (cross-reference to `fases/01–06`)

Assets: **F14.1** learning-path Gantt/dependency graph; **T14.1** study plan (orig. T13 + hours, prerequisites, resources); **T14.2** lab summary (hardware, time, difficulty).

### 15 Conclusion (1 p.) ← orig. 12

### Glossary (3 pp.) ← orig. 13, T14 (21 terms) expanded to ~90 English terms with cross-references
### References (IEEE)

---

## 3. Consolidated asset list

**Figures (≈ 30; ★ = required by the brief).**

| ID | Title | Chapter | Tool |
|---|---|---|---|
| F1.1 | Reading paths | 1 | Graphviz/mpl |
| F2.1 ★ | Timeline of the field | 2 | mpl |
| F2.2 ★ | Landscape/taxonomy of Physical AI | 2 | Graphviz/mpl |
| F2.3 ★ | Formal sense–predict–decide–act–learn loop | 2 | Graphviz/mpl |
| F3.1 ★ | Sensor fusion pipeline | 3 | Graphviz/mpl |
| F3.2 | Pinhole camera geometry | 3 | mpl |
| F3.3 | Kalman filter worked example | 3 | mpl (computed) |
| F3.4 | Early/mid/late fusion | 3 | mpl |
| F3.5 | Pose graph | 3 | mpl |
| F4.1 ★ | World-model architecture | 4 | Graphviz/mpl |
| F4.2 | RSSM unrolled | 4 | Graphviz/mpl |
| F5.1 ★ | VLA variants: token vs diffusion/flow head | 5 | Graphviz/mpl |
| F5.2 | System 1 / System 2 hierarchy | 5 | Graphviz/mpl |
| F5.3 | Action-chunk timing | 5 | mpl |
| F5.4 ★ | Published VLA benchmark comparison | 5 | mpl (real data) |
| F6.1 | BC compounding error | 6 | mpl |
| F6.2 | Safety filter (CBF/shield) | 6 | Graphviz/mpl |
| F7.1 | Robot software stack | 7 | Graphviz/mpl |
| F7.2 | Latency budget (illustrative) | 7 | mpl |
| F7.3 | MPC receding horizon | 7 | mpl |
| F8.1 ★ | Sim-to-real pipeline with DR | 8 | Graphviz/mpl |
| F8.2 ★ | Digital twin data flow | 8 | Graphviz/mpl |
| F9.1 ★ | Smart-environment reference architecture | 9 | mpl (layered) |
| F9.2 | Coordination patterns | 9 | Graphviz/mpl |
| F9.3 | Event time vs processing time | 9 | mpl |
| F9.4 | OR exercise architecture/sequence | 9 | Graphviz/mpl |
| F9.5 | Warehouse twin architecture | 9 | Graphviz/mpl |
| F10.1 ★ | Governance model state machine | 10 | Graphviz/mpl |
| F10.2 | Standards map | 10 | mpl |
| F10.3 | STPA control structure | 10 | Graphviz/mpl |
| F11.1 ★ | Benchmark chart (real data) | 11 | mpl (real data) |
| F14.1 | Learning-path graph | 14 | mpl |

**Tables:** ≈ 45 (all 14 original tables preserved and extended, plus ~31 new). **Equations:** ≈ 100 numbered. **Algorithms:** ≈ 20. **Code sketches:** ≈ 15 (about 12 tested).

---

## 4. Notation (used consistently across all chapters)

| Symbol | Meaning |
|---|---|
| $t \in \{0,1,\dots\}$ | discrete time step; $\Delta t$ sampling period; $f = 1/\Delta t$ rate |
| $s_t \in \mathcal{S}$ | (true) environment state |
| $o_t \in \mathcal{O}$ | observation |
| $a_t \in \mathcal{A}$ | action (control command) |
| $\ell$ | natural-language instruction |
| $r_t = r(s_t, a_t)$ | reward |
| $c_i(s,a),\ d_i$ | $i$-th constraint cost and its budget (CMDP) |
| $\gamma \in [0,1)$ | discount factor |
| $P(s' \mid s, a)$ | transition model |
| $Z(o \mid s)$ | observation model (POMDP) |
| $\rho_0$ | initial-state distribution |
| $b_t(s)$ | belief: $p(s_t \mid o_{1:t}, a_{1:t-1})$ |
| $\pi_\theta(a \mid \cdot)$ | policy with parameters $\theta$ |
| $\xi = (s_0,a_0,\dots)$ | trajectory (rollout) |
| $G_t,\ J(\pi)$ | return, expected return |
| $V^\pi, Q^\pi, A^\pi$ | value, action-value, advantage |
| $\mathcal{D}$ | dataset of demonstrations/transitions |
| $z_t$ | stochastic latent state (world model) |
| $h_t$ | deterministic recurrent state (RSSM) |
| $q_\phi$, $p_\theta$ | inference (encoder) model; generative model |
| $\mathbf{x}_t,\ \mathbf{P}_t$ | estimator state vector and covariance (filters) |
| $\mathbf{F},\mathbf{B},\mathbf{H}$ | state-transition, control-input, observation matrices |
| $\mathbf{Q},\mathbf{R}$ | process and measurement noise covariances |
| $\mathbf{K}_t$ | Kalman gain (always subscripted) |
| $\mathbf{u}_t$ | control input in classical control (≡ $a_t$ when both views coexist) |
| $\mathbf{K}_c$ | camera intrinsic matrix (subscript *c* avoids a clash with the Kalman gain) |
| ${}^{A}\mathbf{T}_{B} \in SE(3)$ | rigid transform from frame *B* to frame *A*; $\mathbf{R}\in SO(3)$, $\mathbf{p}\in\mathbb{R}^3$ |
| $\mathbf{q}, \dot{\mathbf{q}}$ | joint positions and velocities |
| $\mathbf{J}(\mathbf{q})$ | manipulator Jacobian |
| $H$ | action-chunk length (prediction horizon); $N$ = MPC horizon |
| $\mathbf{A}_t = a_{t:t+H-1}$ | action chunk |
| $\tau \in [0,1]$ | flow-matching time; $k$ = diffusion step, $K$ = number of diffusion steps |
| $v_\theta(\cdot,\tau)$ | learned velocity field (flow matching) |
| $\epsilon_\theta$ | noise-prediction network (diffusion) |
| $\psi(\mathbf{x})$ | control barrier function (safe set $\{\psi \ge 0\}$); $\psi$ is used instead of the usual $h$ to avoid a clash with the RSSM $h_t$ |
| $\mu \sim \Xi$ | simulator parameters drawn from a randomization distribution |
| $\mathbb{E},\ \mathrm{KL}(\cdot\|\cdot),\ \mathcal{N}(\mu,\Sigma)$ | expectation, Kullback–Leibler divergence, Gaussian |
| bold lower-case / bold upper-case | vectors / matrices |

Resolved symbol clashes: Kalman gain vs camera intrinsics ($\mathbf{K}_t$ vs $\mathbf{K}_c$); flow time vs trajectory ($\tau$ vs $\xi$); CBF vs RSSM state ($\psi$ vs $h_t$); chunk length vs MPC horizon ($H$ vs $N$).

---

## 5. References to collect (candidates, grouped by chapter)

Status of every item: **`candidate`**. Stage 2 will confirm existence, full author lists, venue, and the arXiv ID/DOI/URL, and will mark each item `verified` or `needs-check`. No identifiers are written here, so that none are guessed. Items marked † are recent (2025–2026), and their details must be checked with extra care.

### Original 8 (keep)
1. Brohan et al., *RT-2*, 2023
2. Kim et al., *OpenVLA*, 2024
3. Black et al., *π0*, 2024/2025
4. Open X-Embodiment Collaboration, *Open X-Embodiment / RT-X*, 2023
5. NVIDIA, *Cosmos World Foundation Model Platform for Physical AI*, 2025
6. Ha & Schmidhuber, *World Models*, 2018
7. Tobin et al., *Domain Randomization…*, IROS 2017
8. NIST, *AI RMF 1.0* (NIST AI 100-1), 2023

### Ch 2 — Foundations
9. Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed., 2018
10. Kaelbling, Littman & Cassandra, *Planning and Acting in Partially Observable Stochastic Domains*, AIJ 1998
11. Thrun, Burgard & Fox, *Probabilistic Robotics*, 2005
12. Brooks, *Intelligence without representation*, AIJ 1991
13. Pfeifer & Bongard, *How the Body Shapes the Way We Think*, 2006
14. Lee, *Cyber Physical Systems: Design Challenges*, ISORC 2008
15. Duan et al., *A Survey of Embodied AI*, 2022
16. Firoozi et al., *Foundation Models in Robotics: Applications, Challenges, and the Future*, 2023/2024
17. Nilsson, *Shakey the Robot* (SRI Tech. Note 323), 1984
18. Wiener, *Cybernetics*, 1948
19. International Federation of Robotics, *World Robotics* report (latest edition) †

### Ch 3 — Perception, estimation, fusion
20. Kalman, *A New Approach to Linear Filtering and Prediction Problems*, 1960
21. Julier & Uhlmann, *Unscented Filtering and Nonlinear Estimation*, Proc. IEEE 2004
22. Hartley & Zisserman, *Multiple View Geometry in Computer Vision*, 2nd ed., 2004
23. Zhang, *A Flexible New Technique for Camera Calibration*, TPAMI 2000
24. Cadena et al., *Past, Present, and Future of SLAM*, T-RO 2016
25. Campos et al., *ORB-SLAM3*, T-RO 2021
26. Forster et al., *On-Manifold Preintegration for Real-Time Visual–Inertial Odometry*, T-RO 2017
27. Liu et al., *BEVFusion* (multi-task, multi-sensor fusion with unified BEV), 2022/ICRA 2023
28. Li et al., *BEVFormer*, ECCV 2022
29. Radford et al., *CLIP*, ICML 2021
30. Zhai et al., *SigLIP*, ICCV 2023
31. Oquab et al., *DINOv2*, TMLR 2024
32. Kirillov et al., *Segment Anything*, ICCV 2023
33. Ravi et al., *SAM 2*, 2024
34. Mildenhall et al., *NeRF*, ECCV 2020
35. Kerbl et al., *3D Gaussian Splatting*, SIGGRAPH/TOG 2023
36. Guo et al., *On Calibration of Modern Neural Networks*, ICML 2017
37. Hendrycks & Gimpel, *A Baseline for Detecting Misclassified and Out-of-Distribution Examples*, ICLR 2017
38. Ristani et al., *Performance Measures and a Data Set for Multi-Target, Multi-Camera Tracking*, ECCVW 2016
39. Ye et al., *Deep Learning for Person Re-identification: A Survey and Outlook*, TPAMI 2021

### Ch 4 — World models
40. Hafner et al., *PlaNet*, ICML 2019
41. Hafner et al., *Dreamer (Dream to Control)*, ICLR 2020
42. Hafner et al., *DreamerV3*, 2023 (Nature 2025 †)
43. LeCun, *A Path Towards Autonomous Machine Intelligence*, 2022
44. Bardes et al., *V-JEPA*, 2024
45. Assran et al., *V-JEPA 2*, 2025 †
46. Bruce et al., *Genie: Generative Interactive Environments*, ICML 2024
47. Google DeepMind, *Genie 3* announcement/report, 2025 †
48. Ho et al., *Video Diffusion Models*, 2022
49. Brooks et al. (OpenAI), *Video generation models as world simulators* (technical report), 2024
50. Kang et al., *How Far is Video Generation from World Model: A Physical Law Perspective*, 2024
51. Motamed et al., *Do generative video models understand physical principles?* (Physics-IQ), 2025 †
52. Alahi et al., *Social LSTM*, CVPR 2016
53. Salzmann et al., *Trajectron++*, ECCV 2020
54. Hu et al., *Planning-oriented Autonomous Driving (UniAD)*, CVPR 2023

### Ch 5 — VLAs
55. Ahn et al., *Do As I Can, Not As I Say (SayCan)*, CoRL 2022
56. Driess et al., *PaLM-E*, ICML 2023
57. Brohan et al., *RT-1*, RSS 2023
58. Octo Model Team, *Octo: An Open-Source Generalist Robot Policy*, RSS 2024
59. Physical Intelligence, *π0.5*, 2025 †
60. Pertsch et al., *FAST: Efficient Action Tokenization for VLA Models*, 2025 †
61. Zhao et al., *ACT / ALOHA (Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware)*, RSS 2023
62. Chi et al., *Diffusion Policy*, RSS 2023
63. Ho et al., *Denoising Diffusion Probabilistic Models*, NeurIPS 2020
64. Lipman et al., *Flow Matching for Generative Modeling*, ICLR 2023
65. Liu et al., *Rectified Flow*, ICLR 2023
66. Gemini Robotics Team, *Gemini Robotics*, 2025 †
67. NVIDIA, *GR00T N1*, 2025 †
68. Khazatsky et al., *DROID*, RSS 2024
69. Walke et al., *BridgeData V2*, CoRL 2023
70. Grauman et al., *Ego4D*, CVPR 2022
71. Damen et al., *EPIC-KITCHENS-100*, IJCV 2022
72. Hu et al., *LoRA*, ICLR 2022
73. Dettmers et al., *QLoRA*, NeurIPS 2023
74. Kim et al., *OpenVLA-OFT* (fine-tuning VLAs: speed and success), 2025 †

### Ch 6 — Learning for control
75. Pomerleau, *ALVINN*, NeurIPS 1989
76. Ross, Gordon & Bagnell, *DAgger*, AISTATS 2011
77. Ng & Russell, *Algorithms for Inverse Reinforcement Learning*, ICML 2000
78. Ho & Ermon, *GAIL*, NeurIPS 2016
79. Williams, *REINFORCE*, Machine Learning 1992
80. Sutton et al., *Policy Gradient Methods … Function Approximation*, NeurIPS 1999
81. Schulman et al., *PPO*, 2017
82. Schulman et al., *GAE*, ICLR 2016
83. Haarnoja et al., *SAC*, ICML 2018
84. Levine et al., *Offline RL: Tutorial, Review, and Perspectives*, 2020
85. Kumar et al., *CQL*, NeurIPS 2020
86. Altman, *Constrained Markov Decision Processes*, 1999
87. Achiam et al., *Constrained Policy Optimization*, ICML 2017
88. Ames et al., *Control Barrier Functions: Theory and Applications*, ECC 2019
89. Alshiekh et al., *Safe Reinforcement Learning via Shielding*, AAAI 2018
90. Amodei et al., *Concrete Problems in AI Safety*, 2016 (reward hacking)

### Ch 7 — Control and systems
91. Lynch & Park, *Modern Robotics*, 2017
92. Siciliano et al., *Robotics: Modelling, Planning and Control*, 2009
93. Åström & Murray, *Feedback Systems*, 2nd ed.
94. Rawlings, Mayne & Diehl, *Model Predictive Control: Theory, Computation, and Design*, 2nd ed., 2017
95. Hogan, *Impedance Control* (Parts I–III), J. Dyn. Syst. 1985
96. LaValle, *Planning Algorithms*, 2006
97. Karaman & Frazzoli, *Sampling-based Algorithms for Optimal Motion Planning*, IJRR 2011
98. Macenski et al., *Robot Operating System 2: Design, Architecture, and Uses in the Wild*, Science Robotics 2022
99. OMG, *DDS specification* (v1.4) and ROS 2 QoS documentation
100. Sculley et al., *Hidden Technical Debt in Machine Learning Systems*, NeurIPS 2015

### Ch 8 — Simulation, twins, sim-to-real
101. Todorov, Erez & Tassa, *MuJoCo*, IROS 2012
102. Makoviychuk et al., *Isaac Gym*, NeurIPS D&B 2021
103. NVIDIA, *Isaac Lab* paper/docs † (current version)
104. Koenig & Howard, *Gazebo*, IROS 2004
105. Coumans & Bai, *PyBullet*
106. Genesis Authors, *Genesis* (generative physics platform), 2024/2025 †
107. Tao et al., *ManiSkill3*, 2024/2025
108. Peng et al., *Sim-to-Real Transfer … with Dynamics Randomization*, ICRA 2018
109. OpenAI et al., *Solving Rubik's Cube with a Robot Hand*, 2019
110. Kumar et al., *RMA: Rapid Motor Adaptation*, RSS 2021
111. Zhao, Queralta & Westerlund, *Sim-to-Real Transfer in Deep RL for Robotics: a Survey*, SSCI 2020
112. Grieves & Vickers, *Digital Twin: Mitigating Unpredictable, Undesirable Emergent Behavior*, 2017
113. Tao et al., *Digital Twin in Industry: State-of-the-Art*, TII 2019
114. ISO 23247 (Digital twin framework for manufacturing)
115. Alliance for OpenUSD, *OpenUSD* specification/docs †
116. Modelica Association, *FMI standard* (co-simulation)

### Ch 9 — Smart environments
117. Aarts & Wichert, *Ambient Intelligence*, 2009 (or Aarts & de Ruyter 2009)
118. Cook, Augusto & Jakkula, *Ambient Intelligence: Technologies, Applications, and Opportunities*, PMC 2009
119. Maier-Hein et al., *Surgical Data Science for Next-Generation Interventions*, Nature BME 2017
120. Padoy, *Machine and Deep Learning for Workflow Recognition during Surgery*, 2019
121. Gerkey & Matarić, *A Formal Analysis and Taxonomy of Task Allocation in Multi-Robot Systems*, IJRR 2004
122. Korsah, Stentz & Dias, *A Comprehensive Taxonomy for Multi-Robot Task Allocation*, IJRR 2013
123. Kuhn, *The Hungarian Method*, 1955
124. Kreps, Narkhede & Rao, *Kafka: a Distributed Messaging System for Log Processing*, NetDB 2011
125. Akidau et al., *The Dataflow Model*, VLDB 2015
126. IEC 62541 (OPC UA)
127. OASIS, *MQTT Version 5.0*
128. VDA 5050 (AGV/AMR–master control interface), latest version †
129. HL7, *FHIR R4/R5*
130. Wang et al., *Deep Learning for Sensor-based Activity Recognition: A Survey*, PRL 2019
131. Dwork & Roth, *The Algorithmic Foundations of Differential Privacy*, 2014
132. McMahan et al., *Federated Learning (FedAvg)*, AISTATS 2017
133. Wurman, D'Andrea & Mountz, *Coordinating Hundreds of Cooperative, Autonomous Vehicles in Warehouses*, AI Magazine 2008
134. Stern et al., *Multi-Agent Pathfinding: Definitions, Variants, and Benchmarks*, SoCS 2019

### Ch 10 — Safety, security, governance, regulation
135. Leveson, *Engineering a Safer World* (STPA), 2011
136. Kelly & Weaver, *The Goal Structuring Notation*, 2004
137. Sha, *Using Simplicity to Control Complexity* (Simplex), IEEE Software 2001
138. ISO 10218-1/-2 (2025 edition †)
139. ISO/TS 15066:2016
140. ISO 13482:2014
141. IEC 61508 (2010 edition)
142. ISO 26262:2018
143. ISO 21448:2022 (SOTIF)
144. IEC 62443 series
145. ISO/IEC 42001:2023
146. Regulation (EU) 2024/1689 (AI Act) and its application timeline †
147. Regulation (EU) 2023/1230 (Machinery Regulation)
148. Lei nº 13.709/2018 (LGPD), Brazil
149. PL 2338/2023 (Brazilian AI bill), legislative status as of check date †
150. Shostack, *Threat Modeling: Designing for Security*, 2014 (STRIDE)
151. Eykholt et al., *Robust Physical-World Attacks on Deep Learning Visual Classification*, CVPR 2018
152. Adversarial/jailbreak attacks on VLAs or LLM-controlled robots (e.g., RoboPAIR), 2024–2025 †
153. NIST SP 800-82 Rev. 3, *Guide to OT Security*, 2023

### Ch 11 — Evaluation and benchmarks
154. Liu et al., *LIBERO*, NeurIPS D&B 2023
155. Mees et al., *CALVIN*, RA-L 2022
156. Li et al., *SimplerEnv (Evaluating Real-World Robot Manipulation Policies in Simulation)*, CoRL 2024
157. Yu et al., *Meta-World*, CoRL 2019
158. James et al., *RLBench*, RA-L 2020
159. Li et al., *BEHAVIOR-1K*, CoRL 2022 / 2024
160. Dendorfer et al., *MOT20* / *MOTChallenge*, IJCV 2021
161. Agarwal et al., *Deep RL at the Edge of the Statistical Precipice*, NeurIPS 2021
162. Henderson et al., *Deep Reinforcement Learning that Matters*, AAAI 2018
163. Wilson, *Probable Inference … (Wilson score interval)*, JASA 1927

### Ch 12–13 — Case studies, limitations, economics
164. Accenture/NVIDIA/KION public announcements (2024–2025) †
165. Schaeffler humanoid/simulation announcements †
166. Belden public material on vision-based safety †
167. Unilever / WEF Global Lighthouse Network entries for Indian sites †
168. Acemoglu & Restrepo, *Robots and Jobs: Evidence from US Labor Markets*, JPE 2020
169. Brynjolfsson, Mitchell & Rock, *What Can Machines Learn and What Does It Mean for Occupations?*, AEA P&P 2018
170. Reuters (Feb 2023) on the UBS estimate of ChatGPT reaching 100M users (for §1.2)
171. Quote Investigator, on the Gibson attribution (for §1.2)

**Count:** 171 candidates (≥ 80 primary sources expected to survive verification). Stage 2 will prune anything not verifiable and record every decision in `verification_log.md`.

---

## 6. Mapping: original sections → new chapters (rule 5 compliance)

| Original | New location |
|---|---|
| Front note, Resumo, Palavras-chave | Front matter (rewritten as structured abstract; Annex A sentence removed) |
| 1.1–1.3 | 1.1–1.4 |
| 2.1 + T1 | 2.4.3 + T2.4 |
| 2.2 + T2 | 2.3 + T2.2 |
| 2.3 + T3 | 2.1.1 + T2.1 |
| 2.4 | 9.1 |
| 3.1 | 3.1 |
| 3.2 | 4.1, 4.3.1, 4.4.3 |
| 3.3 | 4.6 |
| 3.4 + T4 | 5.1–5.2 + T5.1 |
| 3.5 | 5.5 |
| 3.6 + T5 | 2.5–2.6 |
| 4.1 + T6 | 2.5 |
| 4.2 | 8.1 |
| 4.3 | 8.3.2, 8.3.4 |
| 4.4 | 8.4 |
| 5 + T7 | 2.1.3 + T2.3 |
| 5.1 | 2.1.3, 5.7 |
| 6 + T8 | 12 + T12.1 |
| 7.1 | 9.4 |
| 7.2 + T9 | 9.7 + T9.6 |
| 8.1 + T10 | 10.1 + T10.1 |
| 8.2 + T11 | 10.7 + T10.5 |
| 8.3 | 10.4, 10.7.3 |
| 9 | 13.3 |
| 10 + T12 | 13 + T13.1 |
| 11 + T13, 11.1, 11.2 | 14.1–14.3 |
| 12 | 15 |
| 13 + T14 | Glossary |
| 14.1–14.2 | References / Suggested readings |

## 7. Risks to the plan

1. **Recent works (†) change quickly.** Each is verified on the check date and the date is printed.
2. **Standards are paywalled.** Claims about ISO/IEC standards will be limited to scope and edition information from official catalog pages, never to clause-level content I cannot read.
3. **Toolchain availability** (pandoc, pandoc-crossref, Graphviz) on this machine: to be checked at the start of Stage 2.
4. **Length.** 12 pages for smart environments is the minimum for two worked exercises. If the budget is tight, chapters 6–7 shrink first.
