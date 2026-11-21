# Stage 0 — Audit of `TQ Physical Ai.docx`

- **Input:** `..\TQ Physical Ai.docx` (read-only; never modified)
- **Audit date:** 2026-11-21
- **Method:** full extraction of `word/document.xml` (paragraphs with style names + all 14 tables) using the Python standard library. No content was skipped.
- **Verification status legend used below:**
  - `pre-checked` = consistent with the abstract/key text of the cited source as known to the auditor; **still to be re-confirmed against the PDF in Stage 2** (page/section numbers not yet recorded).
  - `[VERIFY]` = not yet checked, or known to be doubtful.

---

## 1. Document facts

| Property | Value |
|---|---|
| Pages (docProps) | 25 |
| Words / characters | 7,667 / 41,198 |
| Page size | US Letter (12240 × 15840 twips) |
| Language | Brazilian Portuguese (some terms left in English) |
| Headings | 14 level‑1 sections, ~30 level‑2, 2 level‑3 |
| Tables | 14 (numbered "Tabela 1–14") |
| Figures / images | **0** (no embedded images at all) |
| Equations | **0** |
| Code / pseudocode | **0** |
| Footnotes / endnotes | none (no `footnotes.xml` part) |
| References | 8 numbered + 6 "further reading" links |
| Heading styles | Real Word heading styles are used (`Título 1/2/3`), which helps the later conversion |

## 2. Critical findings (blockers)

1. **Annex A (course transcript) is MISSING.** The front matter says "A transcrição integral do curso foi mantida no Anexo A", but the word "Anexo" appears only once in the whole file, and no annex heading or transcript text exists. As instructed, it **will not be recreated**. → Need from you: the transcript source file, or a decision to drop Annex A.
2. **The Table of Contents is stale and belongs to another document.** The TOC field lists "Aulas do curso", "Agentic Thinking 101", "1. Introduction … 12. The Teaching Lens", "Mini dicionário de termos", etc. None of these headings exist in the body. It looks like the TOC was copied from an "Agentic Thinking 101" study and never refreshed. Possible hint: the transcript (Annex A) may live in that other document. → Need from you: confirm.
3. **Only 8 references** for the whole study. The target is ≥ 80 primary sources.

## 3. Current structure (as-is)

| # | Section (PT) | Content type | Tables | Sources cited |
|---|---|---|---|---|
| — | Front note + Resumo + Palavras-chave | Abstract (unstructured) | — | [5] |
| 1 | Introdução (1.1 problema, 1.2 adoção desigual, 1.3 perguntas) | Motivation | — | none |
| 2 | Fundamentos (2.1 ciclo, 2.2 por que agora, 2.3 termos, 2.4 ambientes que pensam) | Conceptual | T1, T2, T3 | none |
| 3 | Arquitetura técnica (3.1 percepção/fusion, 3.2 world models, 3.3 vídeo gerado, 3.4 VLAs, 3.5 corpo como coleta de dados, 3.6 camadas e aprendizado) | Conceptual + literature milestones | T4, T5 | [1]–[6] |
| 4 | Simulação, digital twins, sim-to-real (4.1 três domínios, 4.2 por que simular, 4.3 real-to-sim, 4.4 sim-to-real) | Conceptual | T6 | [7] |
| 5 | Formas de materialização (5.1 humanoides) | Taxonomy | T7 | none |
| 6 | Estudos de caso (KION, Schaeffler, Belden, Unilever) | Vendor/course cases | T8 | course only |
| 7 | Orquestração e escala (7.1, 7.2) | Conceptual | T9 | none |
| 8 | Riscos, segurança, governança (8.1, 8.2, 8.3) | Risk + governance model + NIST AI RMF | T10, T11 | [8] |
| 9 | Trabalho e pessoas | Workforce | — | course only |
| 10 | Limitações e questões em aberto | Open problems | T12 | mixed; 4/8 rows "Curso" |
| 11 | Trilha de especialização (11.1 projetos, 11.2 sinais) | Learning path | T13 | [1]–[8] |
| 12 | Conclusão | — | — | [2][4][5] |
| 13 | Glossário | 21 terms | T14 | — |
| 14 | Referências (14.1 citadas, 14.2 para continuar) | 8 refs + 6 links | — | — |
| A | Anexo A — transcrição | **absent** | — | — |

**Content inventory to preserve (rule 5):** all 14 tables, the five-stage loop, the bicycle-on-car example, the coffee-pouring video example, the "sensors first, motors last" rule, the three knowledge layers, the two learning modes, the three domains (physical/logical/convergent), the four simulation benefits, real-to-sim, the seven embodiment forms, the humanoid triage question, the four case studies, the kitchen orchestration analogy, horizontal vs vertical scaling, the four risks, the four control modes + principles (decision rights, evidence gates, override, rollback), the NIST AI RMF mapping, the workforce section (dangerous/dirty/dull), the 5 proposed projects, the adoption signals, and the 21 glossary terms.

## 4. Claims without external sources

Sections and tables whose claims rest only on the course (explicitly "Curso") or on nothing:

| Location | Claim(s) | Current source | Action |
|---|---|---|---|
| §1.1 | Central hypothesis: value lies in perception and prediction, not in the body | none | Label as the course's thesis; support with literature on perception bottlenecks |
| §1.2 | ChatGPT reached 100M users in ~2 months | none | `[VERIFY]` This is a third-party estimate (UBS/Similarweb via Reuters, Feb 2023), not an official figure. Cite it as such. |
| §1.2 | Gibson quote | "atribuída" | `[VERIFY]` The attribution is commonly made, but the primary source is uncertain. Keep the hedge and cite a quote-investigation source. |
| §2.1, T1 | Five-stage loop; autonomous car / OR examples | none | Formalize (POMDP); cite the AV stack and OR-analytics literature |
| §2.2, T2 | Classical vs foundation-model robotics; "a 2 cm shift can break the process" | none | Cite surveys (e.g., foundation models in robotics); label "2 cm" as illustrative |
| §2.2 | "Robots have built cars since the 1980s" | none | `[VERIFY]` Inaccurate as stated: Unimate was deployed at GM in 1961. Widespread adoption came in the 1970s–80s. Rephrase. |
| §2.3, T3 | Physical vs embodied AI vs robotics; "embodied AI is the older term" | none | `[VERIFY]` Needs a definitional source (e.g., Brooks; Pfeifer & Bongard; NVIDIA glossary for "physical AI") |
| §2.4 | "Thinking environments"; OR overrun example; "half of three people" | course | Back with ambient-intelligence / smart-OR literature |
| §3.1 | Sensor fusion, "sensors first, motors last" | course | Back with state-estimation and fusion literature |
| §3.3 | Video generation as evidence of world models | course | **Contested.** Add counter-evidence (e.g., physics-law evaluations of video models, Physics-IQ-type benchmarks) `[VERIFY]` |
| §3.5 | Egocentric data collection (paid head-camera wearers) | course | Cite egocentric datasets (Ego4D, EPIC-KITCHENS, etc.) `[VERIFY]` |
| T5, T6 | Three knowledge layers; three domains | course | Label as the course's framework; map to digital-twin literature |
| §4.2 | Four simulation benefits | course | Cite digital-twin surveys and standards |
| §4.3 | Real-to-sim "loop closes so fast there is no lag" | course | **Technically incorrect.** There is always latency. Reformulate with explicit latency/synchronization bounds. |
| T7 | Seven embodiment forms (injection moulding AI, airport wheelchair, drones…) | none | Find sources per row `[VERIFY]` |
| §5.1 | Humanoids do useful work "in a few warehouses"; teleoperated demos | course | `[VERIFY]` Find public deployment evidence; cite teleoperation disclosures |
| T8 | All four case studies (KION, Schaeffler, Belden, Unilever) | course (Accenture) | Vendor claims. Search for independent corroboration. "Unilever factory in India" is unidentified. `[VERIFY]` |
| §7, T9 | Kitchen analogy; horizontal vs vertical scaling | course | Map to multi-agent coordination literature |
| T10 | Four risks | course | Back with standards (ISO 10218, IEC 62443), AV liability literature, privacy law |
| §8.2, T11 | Governance model (4 control modes, evidence gates) | course | Formalize (state machine); relate to runtime assurance / simplex architecture |
| §9 | Workforce claims; "some jobs will be eliminated" | course | Back with economic studies `[VERIFY]` |
| T12 rows 5–8 | Generalization, accountability, pilot-to-scale, acceptance | **"Curso"** | Must get external evidence (rule in section K) |
| §11.2 | Adoption signals | course | Keep as advice; no factual claims to verify |

## 5. Factual claims to verify (Stage 2 checklist)

| # | Claim in document | Cited | Pre-check |
|---|---|---|---|
| F1 | RT-2: co-fine-tuning VLM on robot trajectories + web VL tasks; actions as text tokens; emergent generalization; **6k evaluation trials** | [1] | pre-checked (abstract) |
| F2 | Open X-Embodiment: **22 robots, 21 institutions, 527 skills**; positive transfer | [4] | pre-checked (abstract; also 160,266 tasks, 60 datasets, 34 labs: verify) |
| F3 | OpenVLA: **7B**, Llama 2, DINOv2 + SigLIP, **970k** demos, beats RT-2-X (**55B**) by **16.5 pp** over **29 tasks**, LoRA on consumer GPUs | [2] | pre-checked (abstract) |
| F4 | π0: flow matching on a pre-trained VLM; **7 robot configurations, 68 tasks**; laundry folding, table bussing, box assembly | [3] | `[VERIFY]` exact counts and phrasing; venue "RSS 2025" to confirm |
| F5 | Cosmos: WFM platform, video curation, tokenizers, pre-/post-training, open weights; "digital twin of the world" phrasing | [5] | pre-checked (abstract); confirm license wording |
| F6 | Ha & Schmidhuber: unsupervised compressed spatio-temporal representation; tiny controller; training inside the "dream" and transfer back | [6] | pre-checked |
| F7 | Tobin et al.: detector trained only on simulated non-realistic textures; **~1.5 cm** accuracy; grasping in clutter; IROS 2017 | [7] | pre-checked |
| F8 | "RL needs hundreds of thousands of samples; exploration causes damage" attributed to [7] | [7] | `[VERIFY]` the attribution (may come from a different source) |
| F9 | "Largest manipulation datasets have 100k–1M examples" | [2], [4] | `[VERIFY]` exact wording and location |
| F10 | T12: "early VLAs evaluated mostly on high-tolerance pick-and-place" cited as "Revisão do RT-2 [1]" | [1] | **Mis-attribution likely.** That statement fits the π0/OpenVLA discussion better. `[VERIFY]` |
| F11 | NIST AI RMF 1.0 = NIST AI 100-1 (Jan 2023), author Tabassi; four functions; seven trustworthiness characteristics; "v1.0 is under revision" | [8] | Functions/characteristics pre-checked; **revision status as of Nov 2026 `[VERIFY]`** |
| F12 | Further reading: "Cosmos 3 technical report" URL | — | `[VERIFY]` existence and content |
| F13 | ChatGPT 100M users in ~2 months | — | `[VERIFY]` (see §4) |
| F14 | Robots building cars since the 1980s | — | Incorrect as stated (see §4) |
| F15 | All case-study outcomes (T8) | course | vendor claims `[VERIFY]` |
| F16 | Reference metadata (authors, venues) for [1]–[8] | — | Complete author lists and DOIs are needed for IEEE style. [8] needs its DOI (10.6028/NIST.AI.100-1, `[VERIFY]`). |

## 6. Inconsistencies

1. **Loop stages:** §2.1's heading says "sentir, prever, agir" (3 stages), but Table 1 and the abstract use 5 stages (perceber, prever, decidir, agir, aprender). §3.6 and §11.1 use "sentir-prever-agir" again. → Use the 5-stage loop everywhere.
2. **Abstract vs body:** The abstract says the key change is "not in hardware", while §2.2 says hardware improves but "is not decisive". These are compatible but worded differently. Harmonize.
3. **T3 categorization:** "Autonomous car" appears under both Physical AI and Embodied AI. That is defensible, since one is a superset of the other, but it should be stated explicitly. Robotics is defined as "with or without learning", yet T3 only lists the classical, programmed version.
4. **"Sem nenhum robô visível" (§1.1) vs T3 "robô cachorro"/"robô cirúrgico":** the smart-OR example sometimes includes a surgical robot and sometimes does not. Clarify.
5. **Real-to-sim "no lag"** contradicts basic systems engineering (see §4).
6. **Front note** promises Annex A, but it is absent. The TOC is from another document.
7. **Table numbering** is fine (1–14 sequential), but the tables are not cross-referenced from the text in several places (T5, T6, T9).
8. **Case-study caveat:** §6 correctly says the outcomes are unverified. T12, however, uses "Curso" as evidence alongside peer-reviewed papers without distinguishing the evidence levels.

## 7. Terminology problems (relevant for the English rewrite)

| Issue | Example | Recommendation (EN) |
|---|---|---|
| False friend | "escalonamento" used for *escalation* (in PT it usually means *scheduling*) | "escalation" (and reserve "scheduling" for OR/warehouse scheduling) |
| Inconsistent PT/EN | "gêmeo digital" vs "digital twin"; "sensor fusion" untranslated | Single EN term + glossary |
| Spelling | "Stop-and-Roll Back" | "stop-and-roll-back" (or "stop and roll back") consistently |
| Loose term | "co-ajuste fino" | "co-fine-tuning" (RT-2 term) |
| Overloaded "world model" | Used for (a) learned latent dynamics, (b) video generators, (c) digital twins | Define the three senses formally and keep them distinct |
| "Real-to-sim" | Used for a *continuously synced twin* | In the literature, real-to-sim usually means *reconstructing a simulation from real data*. Keep the course usage but flag the difference. |
| "Physical AI" definition | Attributed to [5] (Cosmos) | Note that it is a vendor-originated term (NVIDIA). Contrast it with academic "embodied AI". |
| Humanoid "generalizing" vs "scripted" | Informal | Define: open-loop replay, teleoperation, learned policy (in-distribution / OOD) |

## 8. Gap analysis vs. target (topics A–M)

Legend: ● covered adequately · ◐ mentioned informally · ○ absent

| Topic | Status | What exists | Main gaps |
|---|---|---|---|
| A. Foundations | ◐ | Definitions, 5-stage loop, "why now" | History/timeline, CPS & ambient intelligence, **MDP/POMDP formalism, closed-loop latency/frequency** |
| B. Perception & fusion | ◐ | Narrative on sensor fusion | All modalities, camera models, calibration, time sync, **Bayes/KF/EKF/UKF/PF with derivations**, BEV/occupancy, multi-camera tracking, Re-ID, SLAM/VIO, DINOv2/SAM/CLIP, NeRF/3DGS, uncertainty/OOD |
| C. World models | ◐ | Ha & Schmidhuber, Cosmos, video-gen argument | Formal definition, PlaNet/Dreamer (RSSM, ELBO), JEPA/V-JEPA, Genie, diffusion/AR video WMs, trajectory prediction, **evaluation & the "are video models world models?" debate** |
| D. VLAs | ◐ | T4 (RT-2, OXE, OpenVLA, π0, Cosmos) | SayCan, PaLM-E, RT-1, Octo, π0.5+, Gemini Robotics, GR00T; action tokenization/FAST, chunking, **diffusion policy & flow matching math**, System 1/2, data scaling, LoRA/quantization/latency budgets, full comparison table |
| E. Learning for control | ○ | Two informal "learning modes" | BC, DAgger, IRL, offline/online RL (PPO, SAC), **policy-gradient derivation**, RL fine-tuning of VLAs, reward design, safe RL (CMDP, CBF, shielding) |
| F. Control & systems | ○ | — | Kinematics/dynamics, PID/LQR/MPC/impedance, motion planning, **ROS 2 / DDS / QoS, real-time, edge vs cloud, observability, MLOps** |
| G. Simulation, twins, sim2real | ◐ | Benefits, real-to-sim, DR with Tobin | Simulator landscape (MuJoCo, Isaac, Gazebo, PyBullet, Genesis), OpenUSD, co-simulation, SysID, **DR formalization**, domain adaptation, RMA, evaluation protocols, synthetic-data pipelines |
| **H. Smart environments (main focus)** | ◐ | §2.4, T7 row, case studies, §7 orchestration | Taxonomy, **reference architecture figure**, multi-agent coordination & task allocation, event-driven/streaming, **OPC UA / MQTT / VDA 5050 / FHIR / OpenUSD**, privacy-preserving sensing, activity recognition, **two hypothetical worked designs** (OR, warehouse twin) |
| I. Safety, governance, regulation | ◐ | 4 risks, governance model, NIST AI RMF | HARA/FMEA/STPA, safety cases, runtime monitoring; **ISO 10218, ISO/TS 15066, ISO 13482, IEC 61508, ISO 26262, ISO 21448, IEC 62443, ISO/IEC 42001**; EU AI Act, EU Machinery Regulation, LGPD, Brazilian AI bill (status as of check date); STRIDE, adversarial attacks |
| J. Evaluation & benchmarks | ○ | — | LIBERO, CALVIN, SimplerEnv, Meta-World, RLBench, ManiSkill, BEHAVIOR, MOT/Re-ID benchmarks; statistics; critical reading |
| K. Limitations | ◐ | T12 (8 rows, half course-only) | External evidence per row; scaling, long-horizon, dexterity, guarantees, energy, cost, economics |
| L. Learning path & labs | ◐ | T13 + 5 project ideas | Hours, prerequisites, **reproducible lab specs** (goal/setup/steps/outputs/pitfalls) |
| M. Glossary & notation | ◐ | 21 PT terms | Full EN glossary with cross-refs; **notation table** |
| Figures | ○ | none | All 11+ required figures |
| Math / pseudocode / code | ○ | none | Throughout |
| Annex A | ○ | **absent** | Needs the source file from you |

**Size estimate:** the current content would cover roughly 15–18 pages of the target in English. About 45–80 pages are new material, so Stages 2–3 carry most of the effort.

## 9. Assets worth keeping as-is (translated)

- The **didactic hooks** (fire hose of sensor data, coffee-pouring video, bicycle on a car rack, glass at the edge of the table, the messy-handoff heuristic, the kitchen analogy). They are good pedagogical openers for each chapter.
- **T1, T2, T5, T6, T9, T10, T11** become the backbone of chapters A, G, H, and I once they are formalized and sourced.
- The **governance model** (T11) maps naturally onto a formal state machine and onto runtime-assurance ("simplex") architectures.

## 10. Author decisions (2026-11-21)

| Topic | Decision |
|---|---|
| Annex A | **Discarded.** Not part of the deliverable. The front-matter sentence promising it will be removed in the English version. |
| Stale TOC | Will be regenerated automatically in the final .docx. |
| Page layout | **A4** |
| Tooling | Python packages may be installed at user level (python-docx, matplotlib, graphviz/pandoc if needed) |
| Working folder | `roadmap-physical-ai\physical-ai-study\` |
| Stage 0 | Approved → proceed to Stage 1 |
