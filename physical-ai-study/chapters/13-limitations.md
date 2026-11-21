# Limitations, Open Problems and Research Directions {#sec:limits}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) state the main unsolved problems of Physical AI with external evidence for each; (2) separate course opinions from published findings; (3) discuss workforce and economic aspects with reference to empirical studies.
:::

## What is not yet solved {#sec:unsolved}

[@tbl:limits] preserves the eight rows of the original document and adds external evidence to each; rows that previously cited only the course now cite published sources, and new rows cover topics the master plan required.

Table: Open problems, current state and evidence (original rows extended; "course" marks claims from the course). {#tbl:limits}

| Topic | Current state | Evidence |
|---|---|---|
| World models | The least mature part of the stack; visible errors (objects deform or vanish); visual realism does not imply physical understanding | Course; [@nvidia2025cosmos; @kang2024physlaw; @motamed2025physicsiq] |
| Scarcity of physical data | The largest manipulation datasets hold 100k–1M trajectories, a fraction of vision-language corpora; collecting actions is slow and can cause harm | [@kim2024openvla; @oxe2023; @khazatsky2024droid] |
| Breadth of skills | Early VLAs were evaluated mainly on tolerant pick-and-place-style tasks; RT-2 reports that semantic generalization did not yield new motor skills beyond those in robot data (Sec. "Limitations" of [@brohan2023rt2]); dexterity and long-horizon tasks remain frontiers | [@brohan2023rt2; @black2024pi0; @mees2022calvin] |
| Reality gap | Persists; randomization and adaptation mitigate but do not eliminate it | [@tobin2017dr; @zhao2020sim2realsurvey; @kumar2021rma] |
| Real generalization | Systems impress on some tasks and are slow or clumsy on unfamiliar ones; no robot does everything | Course; [@li2024simpler; @pi2025pi05] |
| Accountability | The law is unclear on where blame falls in a distributed stack; AI-specific regulation is being phased in | Course; [@eu2024aiact; @eu_ai_act_omnibus; @br2023pl2338] |
| From pilot to scale | Many organizations remain stuck in pilots that work in demos and fail on the line; some buy hardware before identifying use cases | Course; [@sculley2015debt] (production ML debt) |
| Acceptance and skills | Trust, the ability to supervise, and skills to work with autonomy | Course; [@brynjolfsson2018ml] |
| Safety guarantees for learned policies | Guarantees exist for models (CBF, Simplex) but not for learned perception and policies in open worlds | [@ames2019cbf; @sha2001simplex; @iso21448] |
| Security of language-driven robots | LLM-controlled robots can be jailbroken into harmful actions | [@robey2024robopair; @eykholt2018robust] |
| Evaluation | Small trial counts, saturated benchmarks and non-comparable protocols | [@agarwal2021precipice; @henderson2018matters] |
| Energy, latency and cost | Billion-parameter policies strain edge compute and control rates; inference cost per action matters at fleet scale | [@kim2024openvla; @kim2025oft; @pertsch2025fast] |

::: {.callout-important}
**Open question.** The market is betting that the approach driving the rest of this study (large models trained on broad data) will let robots generalize from one narrow task to many. Whether this happens is one of the big open questions in technology today. The trajectory resembles that of language models, but the analogy does not guarantee the same pace, given the bottleneck of physical data (course; see also [@firoozi2023fm]).
:::

## Research directions {#sec:directions}

- **Data**: cross-embodiment pooling [@oxe2023], human egocentric video [@grauman2022ego4d], simulation and world-model-generated data [@nvidia2025cosmos], and data flywheels from deployments.
- **Action and control**: efficient action tokenization [@pertsch2025fast], flow and diffusion heads [@black2024pi0; @chi2023diffusionpolicy], hierarchical fast/slow systems [@nvidia2025gr00t].
- **World models for decisions**: action-conditioned and representation-space prediction [@assran2025vjepa2]; evaluation by decision utility.
- **Assurance**: runtime monitors, safety filters around learned policies, and safety cases for ML components.
- **Smart environments**: interoperability (Chapter [-@sec:smart]), privacy-preserving perception, multi-agent orchestration that mixes optimizers, LLM agents and people.

## Work and people in the system {#sec:workforce}

The original document argues that Physical AI is not about removing people but about redesigning work so that people and intelligent systems complement each other. The more useful question is not "how many jobs does this replace?" but "where do people fit, and how do we design the space so that people and technology cover each other's weaknesses?". The course acknowledges that replacement is real and that some roles will disappear.

- **Where to automate first**: map tasks by how *dangerous, dirty and dull* they are. The course example is work on electrical systems with explosion risk, where using AI and machines protects people.
- **Division of strengths**: machines for precision, endurance and repetitive or high-force tasks; people as the final escalation point, for judgement, creativity, care and accountability.
- **Condition for success**: the most successful deployments will be those where people understand the system, trust it and know how to intervene.
- **Paradigm shift**: from "coding behaviour" to "teaching behaviour", from systems that execute instructions to systems that learn, adapt and make context-sensitive decisions.

**Empirical evidence.** Acemoglu and Restrepo estimated, for US commuting zones from 1990 to 2007, that one more robot per thousand workers reduces the employment-to-population ratio by about 0.2 percentage points and wages by about 0.42% [@acemoglu2020robots]. Brynjolfsson and Mitchell argued that machine learning affects *tasks* rather than whole occupations, and that most occupations contain some tasks suitable for ML but few are fully automatable [@brynjolfsson2018ml]. These studies concern industrial robots and ML in general, not foundation-model robots; their transfer to Physical AI is an open question. The IFR reports a global operational stock of industrial robots of about 5.08 million units, with 603,307 installed in 2025 [@ifr_worldrobotics].

## Key takeaways {.unnumbered}

- Data, world-model fidelity, dexterity, long horizons, guarantees and evaluation are the main open problems.
- Several course claims about adoption and acceptance are plausible but rest mainly on practitioner experience.
- Workforce effects are real and measured for classical robots; for Physical AI they are not yet measured.

## Review questions {.unnumbered}

1. *Why is physical data scarcer than text?* It must include actions, collected on hardware, slowly and with risk.
2. *What does Physics-IQ suggest about world models?* Realism ≠ physical understanding.
3. *What is the main limit of CBF guarantees for learned systems?* They depend on model and perception accuracy.
4. *What did Acemoglu and Restrepo find?* Negative effects of robots on employment and wages in exposed US areas.
5. *Where should automation start according to the course?* Dangerous, dirty and dull tasks.

## Suggested readings {.unnumbered}

Firoozi et al. [@firoozi2023fm]; Acemoglu and Restrepo [@acemoglu2020robots]; Brynjolfsson and Mitchell [@brynjolfsson2018ml].
