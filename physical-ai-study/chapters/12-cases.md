# Case Studies {#sec:cases}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) describe four industrial Physical AI initiatives reported in the course and what kind of evidence supports each; (2) map each to the reference architecture of Chapter [-@sec:smart]; (3) extract the common adoption pattern; (4) distinguish vendor claims from independently verified results.
:::

## Nature of the evidence {#sec:cases-evidence}

The cases below were presented in the course as projects led by Accenture with partners such as NVIDIA and Microsoft. The original document analysed them from a technical angle: which problem, which combination of technologies and which initial result was described. **All outcomes are as reported by the course or by the companies' own press releases; they were not independently verified.** For this edition, each case was checked against public sources ([@tbl:case-sources]). Only Unilever has independent corroboration (a World Economic Forum recognition), and even that is a recognition programme based on submitted data, not an audited study.

Table: Public sources found for each case (checked for this study; see `verification_log.md`). {#tbl:case-sources}

| Case | Public source | Type | Independent corroboration |
|---|---|---|---|
| KION | Accenture press release, 6 Jan 2025 (CES) [@case_kion] | Vendor/partner announcement | None found |
| Schaeffler | Accenture press release, 31 Mar–1 Apr 2025 (Hannover Messe) [@case_schaeffler] | Vendor/partner announcement; simulation proof of concept | None found; Accenture discloses a 2024 investment in Sanctuary AI |
| Belden | Press release, 28 Oct 2025 [@case_belden] | Vendor/partner announcement; pilot | None found |
| Unilever | World Economic Forum Global Lighthouse Network, 15 Jan 2026 [@case_unilever] | Third-party recognition | Partial: WEF Lighthouse designation |

## KION: warehouse digital twin {#sec:case-kion}

**Problem (course).** Warehousing complexity: variable demand, labour availability, inventory movement and order-fulfilment performance.

**Approach.** A digital twin of the warehouse covering forklifts, pallets, conveyors, robots and human workflows, built with NVIDIA; simulation of robot fleets and scenarios before changing the real world; orchestration platforms. The public release describes use of NVIDIA's Omniverse "Mega" blueprint to test and optimize robot fleets in a warehouse twin, assigning tasks to virtual robots before deployment [@case_kion]. **KPIs**: order-to-ship cycle time, processing errors and safety incidents.

**Reported outcome (course; not verified).** Significant savings in virtual commissioning, shorter deployment timelines, better schedule management and lower capital expenditure.

**Architecture mapping.** Twin and simulation (layers 4–5 of [@fig:architecture]) used *before* actuation, i.e., Exercise B of [@sec:ex-wh] at the design stage.

## Schaeffler: allocating tasks across a heterogeneous workforce {#sec:case-schaeffler}

**Problem (course).** Responding to volatility and complexity by integrating robots alongside employees and existing automation.

**Approach.** A proof of concept in simulation (with NVIDIA and Microsoft) to plan the installation and compare scenarios: AMRs for transport, robot arms for precision handling and humanoids that learn by observing captured human movements fed into the simulation. The public release describes Agility Robotics' Digit performing material handling such as tote handling and transport in a digital twin of a Schaeffler facility, Sanctuary AI's Phoenix learning tasks in Omniverse by observing simulations, and simulated KPI data fed into Microsoft Fabric [@case_schaeffler].

**Reported outcome (course; not verified).** A plan of which task goes to an AMR, an arm, a humanoid, simple automation or a person; more flexible and adaptive manufacturing environments.

**Architecture mapping.** The output is a task-allocation decision across heterogeneous agents, the problem formalized in [@eq:assignment]. It is a simulation result, not a production deployment.

## Belden: a virtual safety fence {#sec:case-belden}

**Problem (course).** Labour shortages, rapid facility modernization and high injury risk where vehicles, equipment and people interact.

**Approach.** A safety system combining computer vision and closed-loop control (with NVIDIA) that forms a "virtual fence": if a worker enters a hazardous zone while robots operate, machines pause until the person leaves. The public release names Accenture's Physical AI Orchestrator, NVIDIA Omniverse and Metropolis [@case_belden].

**Reported outcome (course; not verified).** Initial pilots with improvements in throughput, capital efficiency and real-time safety monitoring.

**Architecture mapping and caution.** Edge perception (layer 2) driving actuation (layer 6) with a stop rule, i.e., mode 4 of [@eq:modes] applied locally. Under the machinery safety standards (Chapter [-@sec:safety]) a vision-based function that protects people must meet the integrity requirements of a safety function; a camera-based "virtual fence" may complement, but should not be assumed to replace, certified protective devices unless it is itself certified.

## Unilever: a factory that learns {#sec:case-unilever}

**Problem (course).** Turning a manufacturing site in India into a system that learns.

**Approach.** A combination of AI, computer vision, real-time operational data, digital twins and autonomous decision support.

**Reported outcome (course).** The factory monitors itself, identifies problems before they affect production and guides operators with real-time recommendations.

**Independent source.** In January 2026 the World Economic Forum's Global Lighthouse Network (Wave 15) recognized Unilever sites in India, including Pondicherry (productivity lighthouse; reported 25% volume growth, 23% defect reduction and three times more product variants) and Gandhidham (sustainability) [@case_unilever]. The course does not name the site, so the match between the course case and a specific WEF site is the author's inference and should not be read as confirmed.

## The common pattern {#sec:cases-pattern}

The original document identified a common pattern, which the architecture chapters now explain:

1. **Start in simulation** (KION, Schaeffler): the twin and simulator de-risk decisions before touching the real world (Chapter [-@sec:sim]).
2. **Measure with few, clear KPIs** (KION's three): evidence gates need agreed metrics (Chapter [-@sec:eval]).
3. **Coordinate several technologies in one flow** rather than isolated islands (all four): the reference architecture and orchestration (Chapter [-@sec:smart]).
4. **Keep humans in the loop**, either as supervision (Belden, Unilever) or as a source of demonstrations (Schaeffler): the governance modes (Chapter [-@sec:safety]) and imitation learning (Chapter [-@sec:learning]).

## Key takeaways {.unnumbered}

- The four cases are vendor-reported; only Unilever has third-party recognition.
- Three of four are simulation-first or pilot-stage; production-scale evidence is not public.
- The pattern (simulation first, few KPIs, one coordinated flow, humans in the loop) aligns with the architecture and governance proposed in this study.

## Common pitfalls {.unnumbered}

- Citing vendor case studies as evidence of return on investment.
- Treating a proof of concept in simulation as a deployment.

## Review questions {.unnumbered}

1. *Which case has independent corroboration, and of what kind?* Unilever; WEF Lighthouse recognition.
2. *Which formal problem underlies the Schaeffler plan?* Heterogeneous task allocation ([@eq:assignment]).
3. *Which governance mode does the Belden fence implement?* Stop (mode 4), locally.
4. *What are KION's KPIs?* Order-to-ship cycle time, processing errors, safety incidents.
5. *Why be cautious about vision-based safety fences?* Protective functions must meet functional-safety requirements.

## Suggested readings {.unnumbered}

The four primary sources [@case_kion; @case_schaeffler; @case_belden; @case_unilever], read alongside Chapter [-@sec:eval]'s checklist.
