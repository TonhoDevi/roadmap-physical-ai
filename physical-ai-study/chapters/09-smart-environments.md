# Smart Environments {#sec:smart}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) define smart environments and place factories, warehouses, hospitals, retail, buildings and cities in a common taxonomy; (2) draw and explain a layered reference architecture from sensing to governance; (3) choose a coordination pattern for fleets of robots, software agents and people, and formulate task allocation as an optimization problem; (4) design an event-driven data platform with data contracts and the relevant interoperability standards (OPC UA, MQTT, ROS 2, OpenUSD, VDA 5050, FHIR); (5) apply privacy-preserving sensing and human-aware design; (6) carry out a structured design exercise with requirements, architecture, data flows, failure modes and KPIs.
:::

## Definitions and taxonomy {#sec:smart-def}

**Ambient intelligence (AmI)** describes electronic environments that are sensitive and responsive to the presence of people: embedded, context-aware, personalized, adaptive and anticipatory [@aarts2009ami; @cook2009ami]. In this study a **smart environment** is a physical space in which sensing, computation and actuation are distributed across the space itself, so that the *space* closes the sense–predict–decide–act–learn loop of [@fig:loop]. The difference from a robot is the embodiment: the "body" is a building, a floor or a street, its sensors are cameras and IoT devices on walls and machines, and its actuators include robots, conveyors, doors, displays, schedules and people who receive recommendations.

The course places smart environments as the third embodiment ([@sec:embodiments]): "when the value lies in the coordination between people, systems and space" — an operating room, a store without checkout lines, a warehouse that reorganizes itself. [@tbl:smart-domains] organizes the main domains.

Table: Taxonomy of smart environments (synthesis by the author; examples are illustrative). {#tbl:smart-domains}

| Domain | What is sensed | What is actuated | Dominant decision | Key constraints |
|---|---|---|---|---|
| Smart factory | Machine states, quality images, AGV/AMR positions, energy | Robots, AMRs, line parameters, maintenance orders | Scheduling, quality control, material flow | Safety standards, OT security, uptime |
| Warehouse / logistics | Inventory, orders, vehicle and person positions | AMRs, forklifts, sorters, pick lists | Task allocation, routing, slotting | Throughput peaks, mixed traffic with people |
| Hospital / operating room | Staff and equipment location, OR phase, device data, schedules | Schedules, logistics robots, alerts, displays | Scheduling, workflow support | Patient safety, health-data law, sterility |
| Smart retail (cashierless) | Shelf interactions, people tracks, weight sensors | Billing, replenishment, displays | Who took what; restocking | Privacy, accuracy of billing |
| Smart building | Occupancy, temperature, air quality, access | HVAC, lighting, access control | Comfort vs energy | Privacy, legacy building systems |
| Smart city | Traffic, transit, environment, public safety | Signals, transit dispatch, public information | Flow optimization, incident response | Governance, surveillance concerns, scale |

Two properties distinguish smart environments from single robots. First, **many independent decision makers** share the space: robots, software agents, human workers and visitors. Second, **perception is infrastructure-based and continuous**, which makes privacy a design constraint rather than an afterthought ([@sec:human-aware]).

## A reference architecture {#sec:smart-arch}

[@fig:architecture] proposes an eight-layer reference architecture. It is a synthesis for study purposes, consistent with ISO 23247's separation of observable manufacturing elements, data collection and digital-twin entities [@iso23247], and with the course's emphasis on orchestration and governance.

![Reference architecture for a smart environment: sensing, edge, data/streaming, digital twin, reasoning, actuation, human interface and a cross-cutting governance layer. Source: author.](../figures/out/fig9_1_architecture.png){#fig:architecture width=100%}

1. **Sensing layer.** Cameras, LiDAR/radar, RFID/UWB, IoT sensors, PLC signals, robot telemetry (Chapter [-@sec:perception]). Requirements: calibration, acquisition timestamps, health monitoring.
2. **Edge layer.** Compute near the sensors for low-latency perception, filtering and safety functions; anonymization before data leaves the room ([@sec:human-aware]). Safety-critical loops close here (Chapter [-@sec:control]).
3. **Data and streaming layer.** An event log of observations, detections, states and commands; time-series and spatial stores; schemas and data contracts ([@sec:smart-data]).
4. **Digital-twin layer.** The synchronized state of the space with uncertainty and staleness, plus simulation for what-if analysis (Chapter [-@sec:sim]).
5. **Reasoning layer.** Optimizers (scheduling, allocation, routing), predictive models and world models, vision-language models and LLM-based software agents that interpret goals and exceptions.
6. **Actuation layer.** Robots and fleets (through fleet managers and protocols such as VDA 5050), machines and building systems (through OPC UA/BACnet-style interfaces), and *people* (through work orders and recommendations).
7. **Human interface layer.** Dashboards, alerts, explanation and override; the escalation path of the governance model.
8. **Governance layer (cross-cutting).** Guardrails, access control, audit logs, evidence gates, stop-and-roll-back (Chapter [-@sec:safety]).

**Design principles.** (i) *Separate time scales*: safety at the edge in milliseconds, coordination in seconds, planning in minutes to hours. (ii) *Every layer degrades safely*: if the reasoning layer is down, robots finish or pause tasks and the space reverts to manual operation. (iii) *Single source of truth for state*: the twin, fed by the event log. (iv) *Commands are events too*: every actuation is logged with its cause, model version and approver, which makes audits and replays possible.

## Orchestration and multi-agent coordination {#sec:orchestration}

### Orchestration as teamwork

The course uses the analogy of a professional kitchen: two cooks prepare service, one the main course and the other sauces and sides. Neither "orchestrates" the other; each has a role, understands the common goal, exchanges information continuously and adapts. If a dish is late, the other adjusts; if an ingredient is missing, both react. Value does not come from a system above everything issuing commands, but from participants that understand their role, share context, coordinate decisions and respond together to change. In this sense **orchestration is coordinated decision-making in an ecosystem**, not only a software layer.

In engineering terms, this translates into three coordination patterns:

- **Centralized**: a planner with a global view assigns tasks and paths. Optimal for its model, simple to audit; a single point of failure and a scalability limit.
- **Decentralized**: agents decide locally with shared information (consensus, local rules). Robust and scalable; harder to guarantee global properties.
- **Market-based**: tasks are auctioned; agents bid their estimated cost, and the lowest bid wins. A middle ground that naturally handles heterogeneity [@gerkey2004mrta].

### Task allocation

Gerkey and Matarić's taxonomy classifies multi-robot task allocation (MRTA) by whether robots do one or several tasks at a time (ST/MT), whether tasks need one or several robots (SR/MR) and whether assignment is instantaneous or time-extended (IA/TA) [@gerkey2004mrta]; Korsah et al. extended it to interrelated utilities and constraints [@korsah2013mrta]. The simplest class, ST-SR-IA, is the **linear assignment problem**: given $n$ robots, $n$ tasks and costs $c_{ij}$,

$$\min_{x}\sum_{i=1}^{n}\sum_{j=1}^{n} c_{ij}x_{ij} \quad \text{s.t.}\quad \sum_j x_{ij} = 1\ \forall i,\ \ \sum_i x_{ij} = 1\ \forall j,\ \ x_{ij} \in \{0, 1\},$$ {#eq:assignment}

solved exactly in polynomial time by the Hungarian method [@kuhn1955hungarian] ($O(n^3)$ in its efficient implementations). Heterogeneous fleets (AMRs, arms, humanoids, people) fit by making $c_{ij} = \infty$ where agent $i$ cannot do task $j$ and by encoding capability, travel time, battery and ergonomics in $c_{ij}$. This is exactly the kind of decision described in the Schaeffler case (which task goes to an AMR, an arm, a humanoid, simple automation or a person; Chapter [-@sec:cases]).

```{#lst:assign .python caption="Heterogeneous task allocation as linear assignment (tested; code/task_allocation.py)."}
from itertools import permutations
import numpy as np

agents = ["amr_1", "amr_2", "arm_1", "worker_1"]
tasks  = ["move_pallet", "move_tote", "pick_part", "inspect"]
INF = 1e6                                   # "cannot do": large finite cost
# cost = estimated minutes (travel + execution); INF where capability is missing
C = np.array([[ 4,  3, INF, INF],
              [ 6,  2, INF, INF],
              [INF, INF, 1,  INF],
              [ 9,  5,  3,   4]])
# exhaustive search is fine for n = 4; use scipy.optimize.linear_sum_assignment
# (Hungarian-type, polynomial time) for realistic sizes
best = min(permutations(range(len(tasks))),
           key=lambda p: sum(C[i, p[i]] for i in range(len(agents))))
for i, j in enumerate(best):
    print(f"{agents[i]:9s} -> {tasks[j]}")
print("total cost:", int(sum(C[i, best[i]] for i in range(len(agents)))))  # 11
```

Real allocation is time-extended (TA) and online: tasks arrive continuously, so the problem is re-solved on events or periodically, with penalties for re-assigning tasks already in progress. Once tasks are assigned, robots must move without collisions; **multi-agent path finding (MAPF)** computes conflict-free paths on a graph, with standard definitions and benchmarks summarized by Stern et al. [@stern2019mapf]. The Kiva system (now Amazon Robotics) is the canonical industrial example of fleets of mobile robots bringing shelves to pickers [@wurman2008kiva].

### Software agents and LLM-based orchestration

LLM-based software agents increasingly sit in the reasoning layer, interpreting goals ("prioritize urgent orders today"), explaining exceptions and calling tools (optimizers, the twin, fleet managers). The safe pattern is **LLM proposes, optimizer and rules dispose**: the agent produces structured requests that are validated against constraints and guardrails before anything reaches the actuation layer, and every such decision is logged ([@sec:governance-model]).

### Horizontal versus vertical scaling

The course distinguishes two ways to scale a successful pilot ([@tbl:scaling]).

Table: Two ways to scale (from the course, translated). {#tbl:scaling}

| Aspect | Horizontal scaling | Vertical scaling |
|---|---|---|
| Idea | Take a pilot and replicate it at 5, 10 or 20 sites | Expand the underlying capabilities that made the pilot succeed |
| Nature | Replication | Building a reusable foundation (data governance, simulation environments, AI models, operating principles) |
| Guiding question | "How do I make this pilot six times bigger?" | "How do I use this foundation to unlock six new use cases?" |
| Example | The same autonomous material-handling system in several factories | Start with material handling and extend to quality inspection, maintenance, warehouse operations, production planning and safety monitoring |

A practical way to start, also from the course: choose **one value stream** and **two or three measurable KPIs**, build a **minimal reusable foundation**, prove the **closed loop with clear escalation paths**, and only then expand to another unit without redoing the integrations. In architectural terms, the foundation is layers 1–4 and 8 of [@fig:architecture]; use cases mostly add reasoning and actuation components.

## Data platform, events and standards {#sec:smart-data}

### Event-driven design

A smart environment is naturally event-driven: a door opens, a robot reaches a waypoint, a camera detects a person in a zone. An **append-only, partitioned log** such as Apache Kafka decouples producers from consumers, retains history for replay and supports many independent consumers [@kreps2011kafka]. Stream processing must handle out-of-order and late events: the Dataflow model separates *event time* from *processing time* and uses windows, watermarks and triggers to decide when results are complete enough to emit [@akidau2015dataflow]. For a smart space this distinction is not academic: fusion and the twin must be computed in event time (acquisition timestamps), as in [@sec:geometry].

**Topic design (example).** `site.zoneA.camera.07.detections` (high rate, short retention), `site.robots.state` (keyed by robot ID, compacted), `site.twin.entities` (compacted state), `site.commands` (all actuation, long retention, audited), `site.alerts`.

### Data contracts

A **data contract** is a versioned agreement between producer and consumers on schema, semantics, units, frames, timing and quality. In physical systems the semantics that cause most incidents are units, coordinate frames and time.

```{#lst:contract .yaml caption="Example data contract for a detection event (illustrative)."}
name: zone_detection
version: 2.1.0                 # semantic versioning; breaking change => major
owner: perception-team
schema:
  event_time:  {type: timestamp, unit: ns, clock: PTP, meaning: "acquisition time"}
  camera_id:   {type: string}
  frame_id:    {type: string, example: "site_map"}      # coordinate frame of position
  class:       {type: enum, values: [person, forklift, amr, pallet]}
  position:    {type: float[2], unit: m}
  covariance:  {type: float[4], unit: m^2}
  confidence:  {type: float, range: [0, 1], calibrated: true}
quality:
  max_latency_ms: 150          # acquisition -> broker
  max_staleness_ms: 500        # consumers must treat older data as unknown
privacy:
  contains_personal_data: false   # positions only, no images or identities
  retention: P7D
```

### Interoperability standards

[@tbl:standards] lists the standards most relevant to the architecture; versions were checked against official sources (see `verification_log.md`).

Table: Interoperability standards for smart environments. {#tbl:standards}

| Standard | Scope | Role in the architecture | Source |
|---|---|---|---|
| OPC UA (IEC 62541) | Industrial information modelling and client–server/pub–sub communication | Machines and PLCs ↔ data layer | [@iec62541_opcua] |
| MQTT 5.0 (OASIS) | Lightweight pub/sub messaging | IoT sensors ↔ edge/broker | [@oasis_mqtt5] |
| ROS 2 / DDS | Robot middleware | Inside robots and cells | [@macenski2022ros2; @omg_dds] |
| VDA 5050 (v3.0, 2026) | Interface between fleet master control and AGVs/AMRs | Fleet-level orders and state across vendors | [@vda5050] |
| OpenUSD | Scene description and composition | Digital-twin scene | [@aousd_openusd] |
| FMI 3.0 | Model exchange and co-simulation | Simulation components of the twin | [@fmi_standard] |
| HL7 FHIR (R5 current; R4 widely deployed) | Health-data exchange via resources and REST | Hospital scheduling, devices, patients | [@hl7_fhir; @fhir_r4] |
| ISO 23247 | Digital-twin framework for manufacturing | Reference model for the twin | [@iso23247] |

::: {.callout-note}
**Practical note for developers.** Translate at the edges. Keep one internal canonical event model (with frames, units and event time) and write adapters per protocol (OPC UA, MQTT, VDA 5050, FHIR). This is the anti-corruption layer of domain-driven design, applied to the physical world.
:::

### Time-series and spatial data

Most queries in a smart space are *where/when*: "which AMRs were within 2 m of a person in zone A in the last hour?". Store high-rate telemetry in a time-series store with downsampling, keep spatial indexes (grid or R-tree) over the twin's entities, and define coordinate frames centrally (one site frame, documented transforms per sensor).

## Human-aware behaviour and privacy {#sec:human-aware}

Smart environments work *because* they observe; the course calls this "surveillance by default" (Chapter [-@sec:safety]). Design responses:

- **Data minimization at the edge**: compute positions, counts or activity classes at the edge and discard images; prefer modalities that do not identify people (radar, thermal, depth, UWB tags for assets).
- **Activity recognition** from wearable or ambient sensors is a mature field; Wang et al. survey deep-learning approaches [@wang2019har]. Recognize *activities of the process* (e.g., OR phase), not individuals, whenever that suffices.
- **Differential privacy** for released aggregates: a mechanism $\mathcal{M}$ is $(\varepsilon, \delta)$-differentially private if for all neighbouring datasets $D, D'$ (differing in one person) and sets of outputs $S$, $P[\mathcal{M}(D) \in S] \le e^{\varepsilon}P[\mathcal{M}(D') \in S] + \delta$ [@dwork2014dp]. The Laplace mechanism adds noise of scale $\Delta f/\varepsilon$ to a query with sensitivity $\Delta f$; e.g., hourly occupancy counts (sensitivity 1) released with $\varepsilon = 0.5$ get Laplace noise of scale 2.
- **Federated learning** trains models across sites without centralizing raw data: clients train locally and a server averages weights (FedAvg) [@mcmahan2017fedavg]. It reduces, but does not eliminate, privacy risk.
- **Trust and explainability**: people working alongside automated systems need predictable behaviour (signalling intent with lights or sounds), the ability to stop the system, and explanations of decisions that affect them ("task re-assigned because forklift F3 blocked aisle 12").

## Domain notes {#sec:smart-domains}

**Hospitals and operating rooms.** *Surgical data science* aims to improve interventional healthcare by capturing, organizing and analysing data from the operating room [@maierhein2017sds]. Recognizing the surgical workflow (phases, instruments, activities) from video and device data is a core building block [@padoy2019workflow]; it enables predicting remaining surgery duration, which drives OR scheduling, cleaning and patient transport. Health data falls under specific legal regimes (Chapter [-@sec:safety]); FHIR provides the interoperability layer [@hl7_fhir].

**Warehouses.** Goods-to-person fleets [@wurman2008kiva], MAPF [@stern2019mapf] and digital twins for layout and fleet sizing (Chapter [-@sec:cases], KION) are the main ingredients.

**Retail and buildings.** Cashierless retail fuses cameras and shelf sensors to attribute item-taking events to shoppers; the hard parts are multi-camera tracking and re-ID under occlusion ([@sec:fusion]) and the privacy consequences of identity tracking. Smart buildings optimize energy against comfort with occupancy sensing, where privacy-preserving modalities are often sufficient.

**Cities.** Traffic and transit optimization, environmental monitoring and incident response; governance and public acceptance dominate the technical questions.

## Design exercise A (HYPOTHETICAL): operating-room scheduling and logistics {#sec:ex-or}

::: {.callout-important}
**HYPOTHETICAL design exercise.** This section is a didactic design, not a description of a real system, and contains no measured results. All numbers are assumptions for the exercise.
:::

**Context.** A hospital with 12 operating rooms, a central sterile services department (CSSD) and a pharmacy. Surgeries overrun or finish early; turnover (cleaning and setup) is slow when the next team is not ready; instrument trays and supplies arrive late.

**Requirements.**

- R1: Predict each ongoing surgery's remaining duration and update the day schedule every 5 minutes.
- R2: Trigger patient transport, cleaning and tray delivery so that turnover starts within 5 minutes of patient exit.
- R3: Use autonomous mobile robots for tray and supply transport in service corridors.
- R4: No video leaves the OR; no patient identity is processed outside the hospital information system.
- R5: All schedule changes affecting staff are proposals approved by the OR coordinator (human in the loop).

**Architecture (mapping to [@fig:architecture]).** *Sensing*: ceiling depth cameras in ORs (phase recognition at the edge, video discarded), RFID on trays, door sensors, anaesthesia machine states. *Edge*: per-OR box outputs `or.phase` events (e.g., induction, incision, closure, exit) with confidence. *Data*: event log; FHIR adapters read `Appointment`, `Procedure` and `Location` resources [@hl7_fhir]. *Twin*: state of rooms, staff teams (role level only), trays, robots. *Reasoning*: duration model (prior from procedure type and surgeon, updated with phase observations, similar to a Bayes filter over remaining time); schedule optimizer (re-sequencing within constraints); robot task allocator ([@eq:assignment]). *Actuation*: robot fleet manager, transport and cleaning work orders, displays. *Human interface*: coordinator dashboard with proposals and explanations. *Governance*: guardrails (no change to a surgeon's list without approval; no robot in sterile zones), audit log.

**Data flow.** `or.phase=closure` → duration model predicts exit in 18 ± 6 min → optimizer proposes: call next patient now, send cleaning team at exit, dispatch robot with trays for next case → coordinator approves → commands published → robots execute → RFID confirms tray arrival → twin updated.

**Failure modes and mitigations** ([@tbl:or-fmea]).

Table: Failure modes for the hypothetical OR system (illustrative FMEA-style analysis). {#tbl:or-fmea}

| Failure | Effect | Detection | Mitigation |
|---|---|---|---|
| Phase misclassified (e.g., closure too early) | Patient called too early, waits | Low confidence, inconsistent sequence | Confidence threshold; coordinator approval (R5) |
| Network partition between edge and core | Twin stale | Staleness monitor | Fallback to manual board; robots finish current task |
| Robot blocked in corridor | Late trays | Task timeout | Reassign; human runner escalation |
| Wrong tray delivered | Surgical delay, safety risk | RFID mismatch at OR door | Block entry and alert; manual check |
| Model drift (new procedure mix) | Poor predictions | Monitoring of prediction error | Retrain; revert to prior model |

**KPIs (2–3, as the course recommends).** Median turnover time; first-case on-time start rate; tray-late incidents per week. Secondary: overtime hours.

## Design exercise B (HYPOTHETICAL): warehouse digital twin with streaming pipeline {#sec:ex-wh}

::: {.callout-important}
**HYPOTHETICAL design exercise.** Didactic design; no real system or results.
:::

**Context.** A 20,000 m² distribution centre with 40 AMRs (two vendors), 10 forklifts with drivers, 120 pickers and peak seasons.

**Requirements.** R1: twin of all vehicles and people-zones with staleness ≤ 1 s; R2: fleet coordination across vendors via VDA 5050 [@vda5050]; R3: what-if simulation of next-day layout and fleet size; R4: virtual safety zones that slow or stop AMRs near forklifts and people (similar in spirit to the Belden case, Chapter [-@sec:cases]); R5: no identification of individual workers.

**Architecture.** *Sensing*: AMR telemetry (VDA 5050 `state` messages), UWB tags on forklifts, ceiling cameras with edge person detection (positions only). *Data*: MQTT at the edge [@oasis_mqtt5], bridged to a Kafka-style log [@kreps2011kafka]; stream processor builds per-zone occupancy in event-time windows [@akidau2015dataflow]. *Twin*: OpenUSD scene of the building [@aousd_openusd] with live entity poses; simulation in Isaac Sim-class tools for what-if. *Reasoning*: order batching, task allocation, MAPF-based traffic management [@stern2019mapf]. *Governance*: zone rules versioned and approved; every override logged.

```{#lst:wh .python caption="Event-time occupancy per zone with a staleness check (illustrative sketch)."}
from collections import defaultdict
STALE_S = 1.0
last_seen = {}                                   # entity_id -> (event_time, zone, kind)

def on_event(e):                                 # e: dict following the data contract
    last_seen[e["id"]] = (e["event_time"], e["zone"], e["class"])

def zone_occupancy(now):
    occ, unknown = defaultdict(lambda: defaultdict(int)), set()
    for eid, (t, zone, kind) in last_seen.items():
        if now - t > STALE_S:
            unknown.add(zone)                     # stale => zone state unknown, treat as occupied
        else:
            occ[zone][kind] += 1
    return occ, unknown
```

The key design decision is visible in the sketch: **stale is not empty**. A zone whose information is stale must be treated as potentially occupied, so robots slow down there.

**Failure modes.** Clock skew between vendors (mitigation: PTP/NTP monitoring and rejecting events with implausible timestamps); a vendor's AMR ignoring a zone rule (mitigation: vendor-independent speed limits enforced by the fleet manager and physical safety scanners as the last layer); twin desynchronization after a network outage (mitigation: snapshot plus replay of the log).

**KPIs.** Order-to-ship cycle time, picking errors, safety incidents and near misses (the same three KPI families reported for KION in Chapter [-@sec:cases]).

## Key takeaways {.unnumbered}

- In a smart environment the space closes the loop; many decision makers share it and perception is continuous.
- An eight-layer architecture separates time scales and lets every layer degrade safely; governance is cross-cutting.
- Orchestration is coordinated decision-making; task allocation and MAPF give it formal cores.
- Event-time streaming, data contracts and translation at the edges are the back-end skills that transfer directly.
- Privacy is a design constraint: minimize at the edge, aggregate with DP, prefer non-identifying modalities.
- Start with one value stream and 2–3 KPIs; scale vertically on a reusable foundation.

## Common pitfalls {.unnumbered}

- Treating stale state as empty space.
- Integrating each vendor point-to-point instead of via a canonical model and standard interfaces.
- Letting an LLM agent command actuators without validation and logging.
- Collecting identifiable video "just in case".

## Review questions {.unnumbered}

1. *What makes a smart environment different from a robot?* The space is the embodiment; many decision makers; infrastructure perception.
2. *Classify "assign one AMR per transport task right now".* ST-SR-IA, solvable as linear assignment.
3. *How do you encode "a person cannot lift a pallet" in [@eq:assignment]?* An infinite (very large) cost.
4. *Why compute fusion in event time?* Processing-time order differs from physical order under delays.
5. *What does a data contract add to a schema?* Semantics: units, frames, timing, quality and privacy.
6. *Laplace noise scale for counts with $\varepsilon = 0.5$?* $1/0.5 = 2$.
7. *What is the difference between horizontal and vertical scaling?* Replicating a pilot vs reusing a foundation for new use cases.

## Suggested readings {.unnumbered}

Cook et al. [@cook2009ami]; Gerkey and Matarić [@gerkey2004mrta]; Akidau et al. [@akidau2015dataflow]; Maier-Hein et al. [@maierhein2017sds]; Dwork and Roth [@dwork2014dp]; VDA 5050 [@vda5050].
