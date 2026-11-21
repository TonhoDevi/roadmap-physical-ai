# Safety, Governance, Regulation and Security {#sec:safety}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) explain why Physical AI risks differ in kind from digital AI risks; (2) apply HARA, FMEA and STPA and structure a safety case; (3) design runtime assurance with monitors and safe fallbacks; (4) map the main safety, security and AI-management standards to a smart-environment project; (5) state the current regulatory status in the EU and Brazil, with dates; (6) threat-model a cyber-physical system with STRIDE and IT/OT segmentation; (7) formalize the four-mode governance model.
:::

## Four risks that change nature {#sec:four-risks}

The risks of Physical AI form a different category from those of purely digital AI. When a chatbot errs, the result is embarrassment, cost, lost time or money, or a data leak. When a two-tonne car at 100 km/h errs, a person may end up in hospital. The course stresses that the relevant risk is not the science-fiction one (robots that "wake up" and take over) but the ordinary questions of this decade: safety, privacy and accountability. They are "almost boring" next to the fictional version, and precisely for that reason they are the real decisions on the table. [@tbl:risks] preserves the original document's analysis.

Table: Specific risks of Physical AI and the design questions they raise (from the course; translated). {#tbl:risks}

| Risk | Why it is different | Design questions |
|---|---|---|
| Physical consequences | Error stops being a nuisance and becomes real harm; this changes the level of certainty required before switching the system on. | What is the worst plausible harm? How does the system fail safely? |
| Surveillance by default | Smart environments only work because they observe; continuous data collection is the mechanism, not a defect to be fixed later. | Who sees the data? How long is it kept? What else is it used for? |
| Accountability | There is a whole technology stack: model, sensor, supervisor, manufacturer, network operator; the law is still unclear on where blame falls. | Who answers for a wrong decision? How do we prove that safety and compliance were built in? |
| Cybersecurity as public safety | A hacked autonomous vehicle is a two-tonne weapon on a public road; when IT, OT, robotics and sensors are connected, a security failure becomes an operational safety failure. | How are OT networks isolated? How are compromises detected and contained? |

## Hazard analysis {#sec:hazard}

**Hazard analysis and risk assessment (HARA)** identifies hazards, the situations in which they can cause harm and the resulting risk. In ISO 26262 risk is classified by severity, exposure and controllability into Automotive Safety Integrity Levels (ASIL A–D) [@iso26262]; IEC 61508 uses Safety Integrity Levels (SIL 1–4) with target failure measures for safety functions [@iec61508]; machinery uses performance levels in its own standards.

**FMEA (failure mode and effects analysis)** proceeds bottom-up: for each component, list failure modes, effects, causes, detection and mitigation, and rank them (for example by a risk priority number $\text{RPN} = S \times O \times D$ for severity, occurrence and detection on 1–10 scales; RPN has known weaknesses as a ranking, since products of ordinal scales are not ratios). [@tbl:or-fmea] in Chapter [-@sec:smart] is an FMEA-style table.

**STPA (System-Theoretic Process Analysis)** treats safety as a control problem: accidents arise from *unsafe control actions* in a control structure, not only from component failures [@leveson2011safer]. Steps: (1) define losses and hazards; (2) model the control structure (controllers, actuators, sensors, feedback); (3) identify unsafe control actions in four types: not provided, provided when unsafe, wrong timing or order, stopped too soon or applied too long; (4) identify loss scenarios and causes (including flawed process models, i.e., a controller's wrong belief about the state). STPA suits Physical AI particularly well because learned components fail without "breaking": a perfectly working network with a wrong belief is exactly a flawed process model.

**Learned components and SOTIF.** ISO 21448 (Safety Of The Intended Functionality) addresses hazards from functional insufficiencies and foreseeable misuse in the absence of faults, such as a perception system that misses a pedestrian it was never trained on [@iso21448]. It structures the analysis around known and unknown unsafe scenarios and aims to reduce both, which is the right framing for ML-based perception.

## Safety cases and runtime assurance {#sec:safety-case}

A **safety case** is a structured argument, supported by evidence, that a system is acceptably safe for a given application in a given environment. The **Goal Structuring Notation (GSN)** represents it as goals decomposed through strategies into sub-goals supported by solutions (evidence), with explicit context and assumptions [@kelly2004gsn]. For a learned system the argument typically combines: the operational design domain (ODD) where the system may run; evidence from simulation and real tests (Chapter [-@sec:eval]); runtime monitors that detect leaving the ODD; and a verified fallback.

**Runtime assurance** follows the **Simplex** architecture: a high-performance but unverified controller (e.g., a VLA) runs normally, a simple verified safety controller is always available, and a decision module switches to the safety controller when the state approaches the boundary of a recoverable region [@sha2001simplex]. CBF safety filters ([@eq:cbf]) and shields are continuous variants. Monitors can be on inputs (OOD detection, [@sec:uncertainty]), on the internal state (uncertainty, inconsistency between sensors), and on outputs (limits, rate of change, predicted collisions).

## Standards {#sec:standards}

[@tbl:safety-standards] summarizes the standards that the master plan required to be verified; editions were checked against official catalogue pages (see `verification_log.md`).

Table: Safety, security and AI-management standards (status as checked in 2026). {#tbl:safety-standards}

| Standard | Scope | Status / edition | Relevance | Source |
|---|---|---|---|---|
| ISO 10218-1/-2 | Safety of industrial robots (robot; integration) | 2025 editions; part 2 incorporates most of ISO/TS 15066 | Cells, cobots, integration | [@iso10218; @iso10218_2] |
| ISO/TS 15066 | Collaborative robots, incl. power and force limiting | 2016; largely absorbed into ISO 10218-2:2025 | Human–robot contact limits | [@iso_ts15066] |
| ISO 13482 | Personal care robots | 2014; second edition in publication | Service and assistive robots | [@iso13482; @iso13482_ed2] |
| IEC 61508 | Functional safety of E/E/PE systems (generic) | Ed. 2.0 (2010) | SIL, safety life cycle | [@iec61508] |
| ISO 26262 | Functional safety of road vehicles | 2018 | ASIL, automotive | [@iso26262] |
| ISO 21448 | SOTIF | 2022 | ML perception insufficiencies | [@iso21448] |
| IEC 62443 | Security of industrial automation and control systems | Series; e.g., 2-1:2024 | Zones/conduits, security levels | [@iec62443; @iec62443_2_1] |
| ISO/IEC 42001 | AI management system | 2023 | Organizational AI governance | [@iso42001] |
| NIST AI RMF | AI risk management (voluntary) | 1.0 (2023); under revision | Govern, Map, Measure, Manage | [@nist2023airmf] |

The **NIST AI RMF** organizes activities into four functions: *Govern* (culture, policies and responsibilities, cutting across the others), *Map* (context and categorization of the system), *Measure* (assessment against trustworthiness criteria) and *Manage* (prioritization, treatment and monitoring of risks). It is voluntary and not sector-specific; safety and reliability are characteristics of trustworthy systems, together with resilience, transparency, explainability, privacy and fairness [@nist2023airmf]. Version 1.0 is under revision; check the official page for the current state.

::: {.callout-note}
**Practical note (from the original document).** The NIST AI RMF is generic to AI. For physical systems it must be complemented by the functional-safety and robot standards of your sector and jurisdiction; confirm with your safety and compliance function which standards apply.
:::

## Regulation {#sec:regulation}

Status as checked for this study (dates in [@tbl:regulation]; sources in `verification_log.md`, items D12–D16). Regulation is moving quickly; verify again before relying on any date.

Table: Regulatory status relevant to Physical AI (as checked in 2026). {#tbl:regulation}

| Instrument | Status | Relevance | Source |
|---|---|---|---|
| EU AI Act, Reg. (EU) 2024/1689 | In force since 1 Aug 2024; amended by the Digital Omnibus, Reg. (EU) 2026/1744 (in force 27 Jul 2026); high-risk obligations apply from 2 Dec 2027 (Annex III) and 2 Aug 2028 (Annex I products) | AI as safety component of machinery and other Annex I products is high-risk; biometric uses restricted | [@eu2024aiact; @eu_ai_act_omnibus] |
| EU Machinery Regulation, Reg. (EU) 2023/1230 | Applies from 20 Jan 2027, replacing Directive 2006/42/EC | Explicit requirements for machinery with self-evolving behaviour | [@eu2023machinery] |
| Brazil LGPD, Lei 13.709/2018 | In force; supervisory authority ANPD (now Agência Nacional de Proteção de Dados, per Lei 15.452/2026) | Legal bases, sensitive data (health, biometrics), DPIA-like reports | [@br2018lgpd] |
| Brazil AI bill, PL 2338/2023 | Approved by the Senate on 10 Dec 2024; under review in the Chamber of Deputies; not enacted | Risk-based AI regulation | [@br2023pl2338] |

For smart environments, the most immediate legal constraints are usually data protection (video of workers, patients or shoppers; biometric identification) and machinery safety, rather than AI-specific rules.

## Cybersecurity of cyber-physical systems {#sec:cyber}

**Threat modelling with STRIDE.** STRIDE enumerates Spoofing, Tampering, Repudiation, Information disclosure, Denial of service and Elevation of privilege over a data-flow diagram [@shostack2014threat]. Applied to [@fig:twin]: spoofed sensor data or AMR identities (S); tampered commands or model weights (T); missing audit of who approved a command (R); leaked video (I); jammed wireless or flooded broker stopping the fleet (D); a compromised dashboard issuing robot commands (E).

**IT/OT segmentation.** IEC 62443 divides a system into **zones** with security-level targets connected through controlled **conduits** [@iec62443]; NIST SP 800-82 gives guidance for OT security [@nist80082r3]. Practical rules: no direct path from the internet or office IT to controllers; commands to actuators only from authenticated, authorized services through a single audited conduit; safety functions independent of the network.

**Attacks on learned perception and VLAs.** Eykholt et al. showed physical adversarial perturbations (stickers on stop signs) that caused misclassification under varying viewpoints [@eykholt2018robust]. Robey et al. showed that LLM-controlled robots can be **jailbroken** into harmful physical actions, with high attack success on several systems [@robey2024robopair]. Defences: never let a model's output bypass the guardrails and safety layer; validate commands against physical constraints; treat prompts and images as untrusted input.

**Supply chain.** Pre-trained models, datasets, ROS packages and container images are dependencies: pin and sign them, keep a software bill of materials, and scan for known vulnerabilities.

## The governance model: humans set the rules of the game {#sec:governance-model}

Having a person next to each robot approving each decision does not scale. The course argues that the human role migrates from direct control to **governance**: defining objectives, safety limits, escalation rules and acceptable operating conditions, then letting the system operate autonomously within these guardrails. It is the same logic applied to generative AI: one does not review every LLM response, one sets policies, guardrails, monitoring and accountability. Autonomy and responsibility are not opposites: responsible governance is what makes autonomy possible. The principles described in the course are **decision rights, evidence gates, override and rollback**, operationalized in four control modes ([@tbl:modes], [@fig:governance]).

Table: The four control modes of responsible orchestration (from the course; translated). {#tbl:modes}

| Mode | What happens |
|---|---|
| 1. Human pre-validation | Humans set and validate the guardrails |
| 2. Autonomous execution | The AI operates within the guardrails |
| 3. Escalation | If a guardrail is violated, the decision goes to the right person |
| 4. Stop and roll back | Triggered whenever safety, quality or cybersecurity risks arise: undo what is possible and stop the damage from propagating through everything connected |

![The four control modes of responsible orchestration. Source: author, after the course (Table 11 of the original document).](../figures/out/fig10_1_governance.png){#fig:governance width=100%}

**Formalization.** Let $\mathbf{x}$ be the (estimated) state, $a$ a proposed action, and $\hat\sigma(\mathbf{x}, a)$ an uncertainty measure (e.g., OOD score or predictive variance). Mode 1 produces a versioned, approved guardrail set $\mathcal{G} = \{g_i(\mathbf{x}, a) \le 0\}_{i=1}^m$ (speed limits, forbidden zones, budgets, rates) and an uncertainty threshold $\sigma_{\max}$, together with **evidence gates**: a new model version $\pi'$ is promoted only if, on held-out and shadow-mode evaluation, the lower bound of the confidence interval of its success rate exceeds the incumbent's (Chapter [-@sec:eval]) and no guardrail violation was recorded. At run time, for every proposed action:

$$\text{mode}(\mathbf{x}, a) = \begin{cases}
4\ \text{(stop and roll back)} & \text{if } \mathbf{x} \in \mathcal{H} \text{ (hazard or security event detected)},\\
3\ \text{(escalate)} & \text{else if } \max_i g_i(\mathbf{x}, a) > 0 \ \text{ or }\ \hat\sigma(\mathbf{x}, a) > \sigma_{\max},\\
2\ \text{(execute)} & \text{otherwise.}
\end{cases}$$ {#eq:modes}

In mode 3 the action is *not* executed; the system holds a safe state and routes the decision to the person holding the decision right for that guardrail, with a timeout that falls back to a conservative default. Mode 4 drives the system to a safe state, restores the last approved version (models, configurations, guardrails) and isolates affected components. Every transition is logged with the evidence that caused it, which is what answers the accountability questions of [@tbl:risks]. The mapping to the NIST functions is direct: mode 1 implements *Govern* and *Map*, evidence gates implement *Measure*, and modes 2–4 implement *Manage*.

```{#lst:modes .python caption="Mode decision per action (illustrative; guardrails as callables returning violation amount)."}
def decide(x, a, guardrails, sigma, sigma_max, hazard_detected):
    if hazard_detected(x):
        return "STOP_AND_ROLLBACK"
    if any(g(x, a) > 0 for g in guardrails) or sigma(x, a) > sigma_max:
        return "ESCALATE"        # hold safe state, notify decision owner, log evidence
    return "EXECUTE"
```

## Key takeaways {.unnumbered}

- Physical AI changes the nature of risk: physical harm, surveillance by default, diffuse accountability and cybersecurity as safety.
- STPA and SOTIF fit learned systems, which fail through wrong beliefs and functional insufficiencies rather than broken parts.
- Safety cases, Simplex-style runtime assurance and verified fallbacks make learned controllers deployable.
- Standards and regulations are moving; record the edition and the date you checked.
- The four control modes turn "human in the loop" into a scalable, auditable state machine ([@eq:modes]).

## Common pitfalls {.unnumbered}

- Treating a learned model's confidence as a safety argument.
- Letting LLM/VLA outputs reach actuators without guardrail checks.
- Flat networks where office IT can reach controllers.
- Escalation without a named decision owner or a timeout.

## Review questions {.unnumbered}

1. *What does STPA add over FMEA?* Hazards from unsafe control actions and flawed process models, not only component failures.
2. *What gap does ISO 21448 address?* Hazards without faults: functional insufficiencies such as perception limits.
3. *What are the parts of a Simplex architecture?* Unverified high-performance controller, verified safety controller, switching logic.
4. *When do EU AI Act high-risk obligations for Annex I products apply after the Omnibus?* From 2 Aug 2028.
5. *Give one STRIDE threat per letter for a robot fleet.* See [@sec:cyber].
6. *In [@eq:modes], what happens when uncertainty is high but no guardrail is violated?* Escalation (mode 3).
7. *Which NIST function do evidence gates implement?* Measure.

## Suggested readings {.unnumbered}

Leveson [@leveson2011safer]; Kelly and Weaver on GSN [@kelly2004gsn]; Sha on Simplex [@sha2001simplex]; NIST AI RMF [@nist2023airmf]; Shostack [@shostack2014threat]; the EU AI Act consolidated text [@eu2024aiact].
