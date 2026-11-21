# Foundations {#sec:foundations}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to:

1. Distinguish Physical AI, embodied AI, classical robotics, cyber-physical systems and ambient intelligence, and place a given system in that taxonomy.
2. Explain, with evidence, what changed in the last decade and what did not.
3. Write a robot or a smart room as a Markov decision process (MDP) or a partially observable MDP (POMDP), and update a belief by hand.
4. Reason quantitatively about loop rate, latency and their effect on stability.
5. Map the course's conceptual framework (knowledge layers, domains, learning modes) onto the formalism.
:::

This chapter fixes vocabulary and mathematics used in every later chapter. Section [-@sec:terms] delimits terms; [-@sec:history] gives a short history; [-@sec:whynow] separates evidence from narrative in the "why now" question; [-@sec:formal] introduces the formal closed loop; [-@sec:course-framework] and [-@sec:learning-modes] translate the course framework into that formalism.

## Terms and boundaries {#sec:terms}

### Physical AI, embodied AI and classical robotics

The terms are often used interchangeably in industry material, but they are not equivalent. We adopt the following working definitions.

- **Physical AI** is used here, following the course, as an umbrella term: AI systems that *perceive, predict and act on the physical world*, whether or not they have a body of their own. A smart operating room that reschedules surgery, a cashierless store and a learned world model of a warehouse are Physical AI under this definition. The term is recent and mostly industrial (it is, for instance, the framing of NVIDIA's Cosmos platform [@nvidia2025cosmos]); there is no standardized definition, so this one is a convention of this document.
- **Embodied AI** is the subset in which an agent has a body and learns through physical (or physically simulated) interaction. The research tradition is older; its intellectual roots include Brooks' argument that intelligence should be built from situated, embodied behaviour rather than from abstract symbolic world representations [@brooks1991intelligence] and the "morphological computation" view of Pfeifer and Bongard [@pfeifer2006body]. Modern surveys use it for agents trained in simulators on navigation, manipulation and question-answering tasks [@duan2022embodied].
- **Classical robotics** is the engineering discipline that designs and controls physical machines through kinematics, dynamics, control and planning, with or without learning [@thrun2005probabilistic].

[@tbl:terms] extends the original comparison with two neighbouring concepts defined in the next subsection.

Table: Comparison of related concepts (extends the course table). "Body" means a dedicated actuated mechanism. {#tbl:terms}

| Concept | Has a body? | Main focus | Typical examples | Key reference |
|---|---|---|---|---|
| Physical AI (umbrella, this document) | Not necessarily | Perceive, predict and act on the physical world | Smart operating room, cashierless store, world models, autonomous car | Course; [@nvidia2025cosmos] |
| Embodied AI | Yes (real or simulated) | Learning through physical interaction | Autonomous car, robot vacuum, surgical robot, legged robot | [@duan2022embodied] |
| Classical robotics | Yes | Precise control of programmed mechanisms | Welding arm on a production line | [@thrun2005probabilistic] |
| Cyber-physical system (CPS) | Embedded in a physical process | Integration of computation, networking and physical processes; timing correctness | Process-control plant, power grid, medical devices | [@lee2008cps] |
| Ambient intelligence (AmI) | The environment is the "body" | Sensitive, adaptive, unobtrusive environments that respond to people | Smart home, assisted-living apartment, smart ward | [@aarts2009ami; @cook2009ami] |

### Cyber-physical systems and ambient intelligence

A **cyber-physical system** is "an integration of computation with physical processes", where embedded computers and networks monitor and control physical processes, usually with feedback loops in which physical processes affect computations and vice versa [@lee2008cps]. Lee's central point is relevant for developers: in a CPS, *time* is part of correctness. A result that arrives late is wrong, which is not how most back-end software is specified. We return to this in [@sec:time].

**Ambient intelligence** (AmI) is the older research programme of environments that are sensitive and responsive to the presence of people [@aarts2009ami]. Cook et al. characterize AmI systems as sensitive, responsive, adaptive, transparent, ubiquitous and intelligent [@cook2009ami]. Smart environments, the main focus of this document (Chapter 9), sit at the intersection of CPS (timing, safety, control) and AmI (people-centred sensing and adaptation), now augmented with the learned models discussed in Chapters 4 and 5.

::: {.callout-note}
**Practical note for developers.** When you read "Physical AI" in vendor material, ask which of the five rows of [@tbl:terms] is meant. Most deployed value today is in the CPS/AmI rows (sensing and coordination), not in general-purpose robots.
:::

### A taxonomy of embodiments {#sec:embodiments}

Putting intelligence into almost anything with sensing or actuation is possible, from a lighting system to a city. The course argues that the starting question should not be "where can I embed AI?" but "which physical problem do we want to solve, and which embodiment fits it best?" The embodiment must match the task, the operating environment, the safety requirements, the economics and the required variability. [@tbl:embodiments] keeps the course's list and adds the property that usually decides between them.

Table: Forms of embodiment (course table, with the deciding property added). Examples are from the course unless a reference is given. {#tbl:embodiments}

| Form | When it makes sense | Course example | Deciding property |
|---|---|---|---|
| AI embedded in machines and controllers | Parameters must be adjusted in real time | Plastic injection moulding with an AI controller that tunes temperature and pressure per part | Process variability vs fixed recipe |
| Cobots (collaborative robots) | Sharing space with people without a safety cage | Adaptive arms next to operators on an assembly line | Allowed contact forces (ISO/TS 15066, Ch. 10) |
| Autonomous mobile robots (AMRs, autonomous forklifts) | Moving material between stations | Moving parts between assembly stations | Fleet coordination, traffic (Ch. 9) |
| Drones | Inspection of hard-to-reach places | Roof inspection, comparing construction against plans | Airspace rules, battery time |
| Humanoid robots | Human-built spaces or high task variability | Stairs, door handles and benches sized for humans | Generality vs cost and reliability ([@sec:humanoids]) |
| Autonomous vehicles | Transport on public roads or controlled areas | Driverless cars in some cities; an airport wheelchair that takes the passenger to the gate and returns | Safety case (ISO 26262 / ISO 21448, Ch. 10) |
| Smart environments | Value lies in coordinating people, systems and space | Operating room, checkout-free store, self-reorganizing warehouse | Integration and governance (Ch. 9–10) |

#### The humanoid question {#sec:humanoids}

Two robot videos can look identical while showing radically different things: one a choreographed routine (sometimes teleoperated by a person off-camera), the other a learned model attempting a task it has not seen. The scripted routine often looks more impressive; the novel attempt is usually slow and clumsy but represents the larger technical step. The screening question for any demo is therefore: *is this pre-defined behaviour, or is the robot generalizing?* Chapter 11 turns this into an evaluation checklist.

Why build a robot in human form? Because the built world is designed for the human body (stairs, handles, tools, benches, buttons), and a roughly human-shaped robot can enter it without rebuilding it. The counter-argument is equally valid: the human body is hard to engineer, and for a specific task a dedicated machine usually wins; a wheeled cart is better at moving hundreds of kilograms. The humanoid is a bet on generality. According to the course, humanoids today do useful work in a few warehouses and in segments of assembly lines, with clear limits; a domestic "robot butler" does not exist. This is a course assessment, not a measured result; Chapter 13 discusses the evidence.

::: {.callout-warning}
**Rule of thumb (course).** What makes a robot interesting is not the body, motors or hand motions; it is *perception plus prediction*. Chapters 3 and 4 make this precise.
:::

## A short history and timeline {#sec:history}

[@fig:timeline] summarizes milestones referenced in this document. It is a reading aid, not a complete history.

- **Feedback and cybernetics (1940s–1960s).** Wiener framed control and communication in animals and machines as one theory of feedback [@wiener1948cybernetics]. Kalman's filter (1960) gave the recursive state estimator still at the core of robot perception [@kalman1960]. The first industrial robot, Unimate, entered service at a General Motors plant in New Jersey in 1961, unloading hot parts from a die-casting machine [@britannica_unimate], which corrects the original document's statement that robots have built cars "since the 1980s".
- **Deliberative robots (1966–1972).** SRI's Shakey combined perception, symbolic planning and action in one mobile robot [@nilsson1984shakey].
- **Behaviour-based robotics (late 1980s–1990s).** Brooks argued against central world models in favour of layered reactive behaviours [@brooks1991intelligence]. POMDP planning was formalized for AI by Kaelbling, Littman and Cassandra [@kaelbling1998pomdp].
- **Probabilistic robotics (1990s–2000s).** Explicit uncertainty (Bayes filters, particle filters, SLAM) became the dominant paradigm [@thrun2005probabilistic].
- **Physics simulation and deep RL (2010s).** Fast simulators such as MuJoCo [@todorov2012mujoco] enabled learned control; domain randomization showed that models trained only in simulation could transfer to real images [@tobin2017dr]; learned world models re-entered the agenda [@ha2018worldmodels].
- **Foundation models (2022–).** Large models pre-trained on web-scale data were connected to robots: language-model planners grounded by affordances [@ahn2022saycan], transformer policies trained on large robot datasets [@brohan2023rt1], and vision-language-action (VLA) models that output actions directly [@brohan2023rt2; @kim2024openvla; @black2024pi0]. Shared multi-robot datasets [@oxe2023] and world foundation models [@nvidia2025cosmos] followed.

[@fig:landscape] complements the timeline with a qualitative map of which capability layers dominate in each embodiment.

![Landscape of Physical AI: embodiments (columns) × capability layers (rows). Cell shading is the author's qualitative assessment of how central each layer is, not a measurement. Source: author.](../figures/out/fig2_2_landscape.png){#fig:landscape width=90%}

![Timeline of the field. Years are those of the cited publication or event; the Unimate entry is pending a primary source. Source: compiled by the author from the references in the text.](../figures/out/fig2_1_timeline.png){#fig:timeline width=100%}

## Why now: what actually changed {#sec:whynow}

Robot vacuums have bumped into furniture for years and industrial arms have welded car bodies for decades. The surface technology looks the same; what changed underneath is the *source of behaviour*. The idea behind large language models (train one model on very large, diverse data and then ask it to do tasks it was not explicitly programmed for) reached the physical world. [@tbl:classic-vs-fm] keeps the course's comparison.

Table: Classical robotics vs robotics with foundation models (course table; the rightmost column adds evidence). {#tbl:classic-vs-fm}

| Dimension | Classical robotics | Robotics with foundation models | Evidence / comment |
|---|---|---|---|
| How behaviour arises | Hand-programmed motions and poses | Learned from large, diverse data (video, sensors, interaction, simulation) | [@brohan2023rt2; @oxe2023] |
| Scope | One machine, one job | One general model adapted to many tasks and bodies | Cross-embodiment transfer reported in [@oxe2023] |
| Changing task | New engineering, reprogramming | Natural-language instruction or a few examples, then fine-tuning | Fine-tuning on consumer GPUs with LoRA [@kim2024openvla] |
| Strengths | Precision and speed in structured settings | Flexibility and generalization to new situations | Generalization to unseen objects and instructions [@brohan2023rt2] |
| Weakness | Rigidity: a 2 cm offset can break the process (course example) | Young technology: impressive on some tasks, slow or clumsy on others | Success rates far from 100% on unseen tasks (Ch. 5, 11) |
| Typical example | Welding the same part thousands of times | A robot trained on dishes attempting to fold laundry | Course example; laundry folding shown in [@black2024pi0] |

The course argues that cheaper hardware (materials, servos, sensors, motors) matters but is not decisive. It names two factors that weigh more: (1) a learned "mind" that can predict how the physical world behaves (world models, Chapter 4) and (2) a new way to train machines without reprogramming them per task (foundation models and VLAs, Chapter 5). Two external facts support the framing without proving it. First, the installed base is large and growing: the International Federation of Robotics reports about 5.08 million industrial robots in operation and 603,307 new installations in 2025 [@ifr_worldrobotics]. Second, the binding constraint has moved to data: even the largest robot manipulation datasets have on the order of 100K to 1M examples [@kim2024openvla], orders of magnitude below vision and language corpora.

::: {.callout-note}
**Open question.** The course states that Physical AI will have no "ChatGPT moment": it arrives gradually, city by city and site by site. ChatGPT's own moment is itself an analyst estimate (about 100 million monthly users two months after launch, reported by Reuters from a UBS note [@reuters2023chatgpt]). Whether diffusion of Physical AI is gradual is a forecast, not a finding; treat it as a planning assumption.
:::

## Formalization {#sec:formal}

This section introduces the mathematical objects used in the rest of the document. The notation follows the global notation table.

### Markov decision processes

An agent interacts with an environment in discrete time steps $t = 0, 1, 2, \dots$ separated by a sampling period $\Delta t$. A **Markov decision process** (MDP) [@sutton2018rl] is the tuple

$$\mathcal{M} = (\mathcal{S}, \mathcal{A}, P, r, \rho_0, \gamma),$$ {#eq:mdp}

where $\mathcal{S}$ is the state space; $\mathcal{A}$ the action space; $P(s' \mid s, a)$ the probability (density) of moving to state $s'$ after taking action $a$ in state $s$; $r(s,a)$ the expected immediate reward; $\rho_0$ the initial-state distribution; and $\gamma \in [0,1)$ the discount factor. The defining assumption is the **Markov property**: $P(s_{t+1} \mid s_{0:t}, a_{0:t}) = P(s_{t+1} \mid s_t, a_t)$, i.e. the current state contains everything relevant about the past.

A (stochastic) **policy** $\pi(a \mid s)$ gives a distribution over actions. The **return** from time $t$ and the **objective** are

$$G_t = \sum_{k=0}^{\infty} \gamma^{k} r_{t+k}, \qquad J(\pi) = \mathbb{E}_{\xi \sim \pi}\left[G_0\right],$$ {#eq:return}

where $\xi = (s_0, a_0, s_1, a_1, \dots)$ is a trajectory generated by $s_0 \sim \rho_0$, $a_t \sim \pi(\cdot \mid s_t)$, $s_{t+1} \sim P(\cdot \mid s_t, a_t)$. Because rewards are assumed bounded, $|r| \le r_{\max}$, the series converges: $|G_t| \le r_{\max}/(1-\gamma)$.

The **state-value function** is $V^\pi(s) = \mathbb{E}_\pi[G_t \mid s_t = s]$. To derive its recursive form, split the return into its first term and the rest:

$$G_t = r_t + \gamma \sum_{k=0}^{\infty} \gamma^{k} r_{t+1+k} = r_t + \gamma G_{t+1}.$$

Take the conditional expectation given $s_t = s$, condition on the action $a$ and next state $s'$, and use the Markov property, $\mathbb{E}_\pi[G_{t+1} \mid s_t = s, a_t = a, s_{t+1} = s'] = V^\pi(s')$:

$$V^\pi(s) = \sum_{a} \pi(a \mid s) \Big[ r(s,a) + \gamma \sum_{s'} P(s' \mid s, a)\, V^\pi(s') \Big].$$ {#eq:bellman}

[@eq:bellman] is the **Bellman expectation equation**. For finite $\mathcal{S}$ it is a linear system with a unique solution, because the right-hand side is a $\gamma$-contraction in the max-norm [@sutton2018rl]. Chapter 6 builds learning algorithms on it.

**Example (MDP for a warehouse AMR).** State $s$: robot pose on a grid, battery level, and the set of pending pick tasks. Action $a$: move to a neighbouring cell, pick, or dock to charge. Reward: $+1$ per completed task, $-0.01$ per step, $-10$ for a battery-empty event. Already here the Markov assumption is a modelling choice: if humans walk in the aisles and are not in $s$, the process is not Markov in $s$. This motivates the next subsection.

### Partially observable MDPs and belief states

Real systems do not observe $s_t$; they receive sensor readings. A **POMDP** [@kaelbling1998pomdp] adds an observation space and an observation model:

$$\mathcal{P} = (\mathcal{S}, \mathcal{A}, \mathcal{O}, P, Z, r, \rho_0, \gamma), \qquad o_t \sim Z(\cdot \mid s_t).$$ {#eq:pomdp}

The agent acts on the **belief** $b_t(s) = p(s_t = s \mid o_{1:t}, a_{0:t-1})$, a probability distribution over states. Kaelbling et al. show that the belief is a sufficient statistic of the history, so a POMDP is an MDP over beliefs [@kaelbling1998pomdp]. The belief is updated recursively in two steps.

*Prediction* (law of total probability over the previous state, using the transition model):
$$\bar b_{t+1}(s') = \sum_{s} P(s' \mid s, a_t)\, b_t(s).$$

*Correction* (Bayes' rule with the new observation, assuming $o_{t+1}$ depends only on $s_{t+1}$):
$$b_{t+1}(s') = \eta\, Z(o_{t+1} \mid s')\, \bar b_{t+1}(s'), \qquad \eta^{-1} = \sum_{s''} Z(o_{t+1} \mid s'')\, \bar b_{t+1}(s'').$$

Combined:

$$b_{t+1}(s') = \eta\, Z(o_{t+1} \mid s') \sum_{s} P(s' \mid s, a_t)\, b_t(s).$$ {#eq:belief}

[@eq:belief] is the **discrete Bayes filter**. The Kalman filter (Chapter 3) is the special case with linear-Gaussian $P$ and $Z$, where the belief stays Gaussian and the sums become integrals with closed-form solutions [@thrun2005probabilistic].

**Worked example (smart operating room occupancy).** Let $\mathcal{S} = \{\text{occ}, \text{free}\}$. With no action ("observe only"), the room stays occupied with probability 0.9 and a free room becomes occupied with probability 0.2 per step. A motion sensor fires ($o = m$) with $Z(m \mid \text{occ}) = 0.8$ and false-alarm rate $Z(m \mid \text{free}) = 0.1$. Start from $b_0(\text{occ}) = 0.5$.

1. Prediction: $\bar b_1(\text{occ}) = 0.9 \cdot 0.5 + 0.2 \cdot 0.5 = 0.55$, $\bar b_1(\text{free}) = 0.45$.
2. Observation $m$: unnormalized $0.8 \cdot 0.55 = 0.44$ and $0.1 \cdot 0.45 = 0.045$; their sum is $0.485$.
3. Normalize: $b_1(\text{occ}) = 0.44 / 0.485 \approx 0.907$.

One noisy reading moves the belief from 0.50 to 0.91. A second consecutive firing (try it with the code in [@lst:bayes]) gives about 0.98. Note the asymmetry: a sensor with a 10% false-alarm rate is still informative because the likelihood ratio $0.8/0.1 = 8$ is large.

### The sense–predict–decide–act–learn loop as a closed loop {#sec:loop}

The original document describes Physical AI as a closed loop of stages; the course sometimes uses three stages (sense, predict, act) and the document's Table 1 uses five. We adopt the five-stage version and attach one formal object to each stage ([@tbl:loop], [@fig:loop]). The three-stage version is the same loop with *decide* folded into *act* and *learn* left implicit.

Table: The five-stage loop with formal objects and the course's two examples (autonomous car, smart operating room). {#tbl:loop}

| Stage | Technical question | Formal object | Autonomous car (course) | Smart operating room (course) |
|---|---|---|---|---|
| Sense | What is happening now? | $o_t \sim Z(\cdot \mid s_t)$; belief update [@eq:belief] | Cameras, ranges, speed and position fused into one scene | Cameras and sensors following the procedure from the first incision |
| Predict | What happens next? | $p(s_{t+1:t+N} \mid b_t, a_{t:t+N-1})$ (world model, Ch. 4) | Trajectories of pedestrians, cyclists, loose objects | Estimate that the surgery will run over time |
| Decide | Best action under constraints? | $a_t \sim \pi(\cdot \mid b_t, \ell)$, subject to $\mathbb{E}[c_i] \le d_i$ | Brake, swerve or continue | Reschedule the next operation and notify people |
| Act | How to change the environment? | Actuation; $s_{t+1} \sim P(\cdot \mid s_t, a_t)$ | Steering, brake, throttle | Update records, call staff, message the next patient |
| Learn | How to improve from the outcome? | $\theta \leftarrow \theta + \alpha\, \widehat{\nabla_\theta J}$ using $\mathcal{D}$ (Ch. 6) | Updates from fleet data | Refine workflows from outcomes |

Here $\ell$ is a natural-language instruction or goal, $c_i$ and $d_i$ are constraint costs and budgets (formalized as a constrained MDP in Chapter 6), and $\mathcal{D}$ is the logged experience. Two timescales coexist: sense–predict–decide–act runs *online* at the control rate, while *learn* usually runs *offline* on logged data and deploys a new $\theta$ through a release process (Chapter 7). Mixing the two timescales, for example updating a safety-relevant policy online without gates, is a governance decision, not an implementation detail (Chapter 10).

![The sense–predict–decide–act–learn loop as a closed loop. Solid arrows: online path at the control rate $f = 1/\Delta t$, with sensing, compute and actuation delays $d_s, d_c, d_a$. Dashed arrow: offline learning path that updates $\theta$ through a gated release. Source: author.](../figures/out/fig2_3_loop.png){#fig:loop width=95%}

[@lst:loop] states the online part as a deadline-driven loop. A missed deadline must lead to a defined safe action, not to "use whatever arrives later".

```{#lst:loop .text caption="Algorithm: generic sense–decide–act loop with deadlines."}
Input: policy π_θ, belief b_0, period Δt, deadline D ≤ Δt, safe action a_safe
for t = 0, 1, 2, ...:
    t_start ← clock()
    o_t ← read_sensors()                       # timestamped at acquisition
    b_t ← BeliefUpdate(b_{t-1}, a_{t-1}, o_t)  # Bayes filter, Eq. (2.5)
    a_t ← π_θ(b_t, ℓ)                          # may include prediction
    if clock() − t_start > D or not Valid(a_t):
        a_t ← a_safe                           # defined fallback, logged
    send_to_actuators(a_t)
    log(t, o_t, b_t, a_t)                      # data for the Learn stage
    sleep_until(t_start + Δt)
```

### Time: sampling rates, latency, jitter and stability margins {#sec:time}

Loops in Physical AI run at very different rates: low-level joint torque control commonly runs at hundreds of Hz to kHz, perception at camera frame rates (tens of Hz), and VLA policies at a few Hz to tens of Hz, often compensated by predicting chunks of several actions per inference (Chapter 5). Three quantities matter:

- **Period** $\Delta t$ (rate $f = 1/\Delta t$).
- **Latency** $T_d$: time from the physical event to the actuator response, $T_d \approx d_s + d_c + d_a$ (sensing, compute, actuation/transport).
- **Jitter**: the variation of $\Delta t$ and $T_d$ across iterations.

A pure delay $T_d$ has transfer function $e^{-sT_d}$, with unit gain and phase

$$\phi(\omega) = -\omega T_d \ \text{rad}.$$ {#eq:delay}

A sampled loop with a zero-order hold adds roughly half a period of effective delay, so $T_d^{\text{eff}} \approx d_s + d_c + d_a + \Delta t/2$ (a standard approximation in digital control; it holds when $\omega \Delta t$ is small). If the continuous-time loop had phase margin $\mathrm{PM}$ at its gain-crossover frequency $\omega_c$, delay reduces it to

$$\mathrm{PM}_{\text{delay}} = \mathrm{PM} - \omega_c T_d^{\text{eff}} \cdot \frac{180^\circ}{\pi}.$$ {#eq:pm}

**Numeric example.** A loop with crossover at 5 Hz has $\omega_c = 2\pi \cdot 5 \approx 31.4$ rad/s. With $T_d^{\text{eff}} = 50$ ms, the phase lost is $31.4 \times 0.05 = 1.57$ rad $= 90^\circ$, more than the 45–60° margin typically designed in. The same 50 ms is negligible for a loop with 0.1 Hz crossover (0.9°). The rule that follows: *latency budgets are set by the bandwidth of the loop they sit in*. A cloud round-trip may be acceptable for room-level scheduling (Chapter 9) and unacceptable for force control (Chapter 7).

::: {.callout-warning}
**Common pitfall.** Timestamping data at *arrival* in the software instead of at *acquisition* by the sensor. The fused state then mixes measurements of different instants, which acts as unmodelled, variable delay (jitter). Chapter 3 covers time synchronization.
:::

[@lst:bayes] implements [@eq:belief] and reproduces the worked example. It was tested (output 0.9072 and 0.9759 for two consecutive firings; script `code/bayes_filter.py`).

```{#lst:bayes .python caption="Discrete Bayes filter (tested)."}
import numpy as np

# States: 0 = occupied, 1 = free. P[s, s'] = P(s' | s).
P = np.array([[0.9, 0.1],
              [0.2, 0.8]])
Z_motion = np.array([0.8, 0.1])   # Z(o = motion | s)

def belief_update(b, likelihood, P=P):
    prior = P.T @ b               # prediction: sum_s P(s'|s) b(s)
    post = likelihood * prior     # correction (unnormalized)
    return post / post.sum()      # normalization (eta)

b = np.array([0.5, 0.5])
for _ in range(2):
    b = belief_update(b, Z_motion)
    print(round(b[0], 4))         # 0.9072, then 0.9759
```

## The three knowledge layers and the three domains {#sec:course-framework}

The course offers two qualitative frameworks. Both are useful for communicating with non-specialists; here we map them onto the formalism so that they can be used precisely.

**Knowledge layers.** Before acting, a system must understand the world at three complementary layers ([@tbl:layers]).

Table: Knowledge layers of a Physical AI system (course table) with their formal counterpart. {#tbl:layers}

| Layer | What it represents | How it is obtained (course) | Example (course) | Formal counterpart |
|---|---|---|---|---|
| Physics | General rules: pushing moves, releasing makes things fall, collisions depend on mass and force; universal | World models trained on data and video | The same physics holds in a Singapore airport and a Chicago factory | Structure shared across environments in $P$ (priors of a world model, Ch. 4) |
| Environment | The specific place: walls, columns, machines and how they interact | Reality capture: facility scans, synthetic generation, digital replicas | Digital twin of a warehouse | Site-specific parameters of $P$ and $Z$ (maps, geometry, Ch. 8) |
| Current state | What is happening now: temperature, wear, people, moving stock | Sensors, cameras and operational data continuously updating the model | Change of humidity or of a pallet's position | The belief $b_t$ ([@eq:belief]) |

The course stresses that keeping the three layers synchronized is the real hard problem and the difference between a demo and a system that runs reliably in production. Formally, a mismatch in the physics or environment layers is *model error* in $P$ or $Z$, which no amount of filtering of the current state can remove; this is the reality gap of Chapter 8.

**Three domains.** The course's classic example is an industrial arm. In the old model the arm was programmed to go from A to B and repeated it perfectly ten thousand times, until something changed: the part was a few centimetres off, something was in the way, and the arm missed, stopped or broke something, because it never knew what was around it. [@tbl:domains] maps the three domains.

Table: The three domains applied to the robot arm (course table) with their formal counterpart. {#tbl:domains}

| Domain | Function (course) | In the robot arm (course) | Formal counterpart |
|---|---|---|---|
| Physical | The environment itself; sensors and reality capture give a live, precise picture | Perceives that the part moved | $s_t$, $o_t$, $Z$ |
| Logical | The intelligence layer: reasons about what to do | Adjusts the grasp, changes approach speed or asks for help | $b_t$, world model, $\pi_\theta$ |
| Convergent | Where both meet in real time: the world informs the decision, the decision informs the action, the action changes the world | Centres over the part and grasps it; the loop closes continuously | The closed loop of [@fig:loop] with its timing ([@sec:time]) |

In this design the arm stops being a tool and becomes part of a system that perceives, responds to and can shape its environment. The course adds "without human intervention"; in this document we treat the degree of human intervention as a design parameter set by governance (Chapter 10), not as a goal.

## Two modes of learning: observational and experiential {#sec:learning-modes}

The course distinguishes two complementary ways of learning, neither of which requires writing rules:

- **Observational learning** (learning by imitation): the system watches humans do the work and captures tacit knowledge that was never written down: how an experienced technician moves, where they look, how they handle a part. Formally this is learning $\pi_\theta$ from a dataset of demonstrations $\mathcal{D} = \{(o_t, a_t)\}$ by supervised learning (behaviour cloning, Chapter 6), or from human video without actions (Chapter 5).
- **Experiential learning**: the system senses, thinks and acts, then observes the outcome and is fine-tuned. Formally this is reinforcement learning, maximizing $J(\pi)$ in [@eq:return] from interaction, in simulation or carefully in the real world (Chapters 6 and 8).

When mature, a system can run its own simulations and experiment ("if I do this, what happens?"), which is planning with a learned world model (Chapter 4). The two modes are complementary in practice: imitation gives a safe starting policy; experience corrects the compounding errors that pure imitation suffers from (Chapter 6).

## Key takeaways {.unnumbered}

- Physical AI is used here as an umbrella term; embodied AI, classical robotics, CPS and ambient intelligence are distinct, older concepts with their own literature.
- The change of the last decade is the source of behaviour (learned from data instead of programmed), not the hardware; data, not compute, is the main bottleneck for robot learning.
- An MDP assumes the state is observed; real systems are POMDPs and act on a belief updated by [@eq:belief].
- Every stage of the loop has a formal object ([@tbl:loop]); learning usually runs on a slower, gated timescale.
- Latency costs phase margin in proportion to loop bandwidth ([@eq:pm]); budgets must be set per loop.

## Common pitfalls {.unnumbered}

- Treating vendor uses of "Physical AI" as a defined technical category.
- Assuming the Markov property for a state that omits people or hidden variables.
- Judging a robot by a demo video without asking whether it is scripted, teleoperated or generalizing.
- Specifying "real time" without a period, a deadline and a fallback action.
- Timestamping sensor data at arrival instead of acquisition.

## Review questions {.unnumbered}

1. *Is a cashierless store embodied AI?* No body of its own: it is Physical AI in our umbrella sense and an ambient-intelligence/CPS system.
2. *State the Markov property.* $P(s_{t+1} \mid s_{0:t}, a_{0:t}) = P(s_{t+1} \mid s_t, a_t)$.
3. *Why does the Bellman equation [@eq:bellman] follow from $G_t = r_t + \gamma G_{t+1}$?* Taking conditional expectations and using the Markov property replaces $\mathbb{E}[G_{t+1} \mid s']$ with $V^\pi(s')$.
4. *In the occupancy example, what is $b_1(\text{occ})$ if the sensor does not fire?* Likelihoods $0.2$ and $0.9$: $0.2 \cdot 0.55 / (0.2 \cdot 0.55 + 0.9 \cdot 0.45) = 0.11/0.515 \approx 0.214$.
5. *Why is the belief a sufficient statistic?* Because [@eq:belief] computes $b_{t+1}$ from $b_t$, $a_t$ and $o_{t+1}$ only, and the optimal action depends on the history only through the belief [@kaelbling1998pomdp].
6. *How much phase does 20 ms of delay cost at a 10 Hz crossover?* $2\pi \cdot 10 \cdot 0.02 = 1.26$ rad $\approx 72^\circ$.
7. *Which course knowledge layer corresponds to the belief?* The current-state layer.
8. *Name one risk of online learning in a deployed safety-relevant loop.* An unvalidated $\theta$ reaches actuators without passing the evidence gates of Chapter 10.

## Suggested readings {.unnumbered}

- Sutton and Barto, chapters 3–4, for MDPs and Bellman equations [@sutton2018rl].
- Thrun, Burgard and Fox, chapters 2–4, for Bayes filters [@thrun2005probabilistic].
- Kaelbling, Littman and Cassandra for POMDPs [@kaelbling1998pomdp].
- Lee for the timing view of CPS [@lee2008cps].
- Firoozi et al. for a survey of foundation models in robotics [@firoozi2023fm].
