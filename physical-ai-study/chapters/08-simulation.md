# Simulation, Digital Twins and Sim-to-Real {#sec:sim}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) compare current physics simulators and choose one for a task; (2) describe a digital-twin architecture with data ingestion, state synchronization, OpenUSD scene description and co-simulation; (3) formalize the reality gap and domain randomization as robust optimization; (4) explain system identification, domain adaptation and RMA-style adaptation; (5) design a sim-to-real evaluation protocol and a synthetic-data pipeline.
:::

## Why simulate {#sec:why-sim}

The course frames simulation as the third learning mode: a robot can fail a million times in a virtual world at no physical cost, and the experience can be transferred to the real one. The original document listed four benefits of simulation for physical operations, which remain the right starting point:

1. **Greenfield design**: test layouts and flows of a facility before it exists.
2. **Continuous improvement**: try changes to an existing operation without stopping it.
3. **Contingency planning**: rehearse failures, peaks and emergencies that cannot be staged safely.
4. **Agility**: evaluate many options quickly and reconfigure when demand changes.

The same logic applies beyond factories, to data centers, cities and hospitals. For learning, simulation adds massive parallelism: GPU-based simulators such as Isaac Gym run thousands of environments in parallel on one GPU and reported training speedups of two to three orders of magnitude over CPU-based pipelines for some tasks [@makoviychuk2021isaacgym].

## Simulators {#sec:simulators}

Table: Physics simulators commonly used for robot learning (status checked against official sources; capabilities change quickly). {#tbl:simulators}

| Simulator | Origin / licence | Strengths | Typical use | Source |
|---|---|---|---|---|
| MuJoCo | Univ. of Washington, now Google DeepMind; open source | Accurate, fast contact dynamics for articulated bodies; MJX on accelerators | Control and RL research | [@todorov2012mujoco] |
| Isaac Gym → Isaac Sim / Isaac Lab | NVIDIA | GPU-parallel physics (PhysX), photorealistic rendering, OpenUSD scenes | Large-scale RL, synthetic data, digital twins | [@makoviychuk2021isaacgym; @nvidia_isaaclab] |
| Gazebo | Open Robotics; open source | ROS integration, sensor plugins | System integration, navigation | [@koenig2004gazebo] |
| PyBullet | Open source | Easy Python API | Teaching, prototyping | [@coumans_pybullet] |
| ManiSkill3 | UCSD; open source | GPU-parallel simulation and rendering for manipulation | Manipulation benchmarks | [@tao2024maniskill3] |
| Genesis | Open-source consortium (2024) | Unified multi-physics, Python-native | Research; speed claims are self-reported | [@genesis2024] |

ManiSkill3 reports 10–1000x faster simulation with 2–3x less GPU memory than other platforms on its benchmarks [@tao2024maniskill3]. No simulator models everything well: deformables, fluids, friction at small scales, cable dynamics and sensor noise remain sources of the reality gap.

## Digital twins {#sec:twin}

Grieves introduced the digital twin concept as a virtual counterpart of a physical product linked by data flows across its life cycle [@grieves2017dt]; Tao et al. surveyed its industrial uses [@tao2019dtindustry]. ISO 23247 provides a digital-twin framework for manufacturing [@iso23247]. A practical definition for this study: *a digital twin is a model of a physical system whose state is kept synchronized with the real system within a stated latency and accuracy, and which can be used to simulate, predict and command it*. Without the synchronization contract it is a simulation or a 3-D model, not a twin.

[@fig:twin] shows the data flow.

![Digital-twin data flow: sensors and machine signals are ingested, time-aligned and fused into a twin state; simulation and analytics produce predictions and decisions; approved commands flow back to the physical system; discrepancies feed model calibration. Source: author.](../figures/out/fig8_2_twin.png){#fig:twin width=100%}

**Components.**

- **Ingestion** of sensor streams, machine and building signals (OPC UA, MQTT; Chapter [-@sec:smart]) with acquisition timestamps.
- **State synchronization**: estimation (Chapter [-@sec:perception]) produces the twin state with uncertainty; each entity has a *staleness* (age of last update).
- **Scene description**: **OpenUSD** (Universal Scene Description), originally from Pixar and now standardized by the Alliance for OpenUSD, describes geometry, materials, physics and composition in layers, so different teams can edit the same scene non-destructively [@aousd_openusd].
- **Co-simulation**: coupling simulators of different domains (robot physics, conveyor PLC logic, electrical models). The **Functional Mock-up Interface (FMI)** standardizes exchange of models as Functional Mock-up Units [@fmi_standard].
- **Real-to-sim**: reconstructing the scene from reality (scans, 3D Gaussian Splatting [@kerbl20233dgs]) and calibrating parameters from logs.

::: {.callout-note}
**Correction to the original text.** The original document stated that a real-to-sim twin reflects the real environment "with no lag". Physically, every twin lags reality by at least sensing, transport and processing time. The correct engineering statement is *bounded* lag: specify, per entity, the maximum staleness (e.g., robot poses ≤ 100 ms, inventory ≤ 5 s) and design decisions to tolerate it.
:::

## The reality gap {#sec:gap}

Let $\xi$ denote simulator parameters (masses, friction, latencies, textures, lighting, sensor noise). A policy optimized in a simulator with parameters $\xi_{\text{sim}}$ maximizes $J(\pi; \xi_{\text{sim}})$, but what matters is $J(\pi; \xi_{\text{real}})$. The **reality gap** is the performance loss $J(\pi^\star_{\text{sim}}; \xi_{\text{real}}) - J(\pi^\star_{\text{real}}; \xi_{\text{real}})$, caused by $\xi_{\text{sim}} \ne \xi_{\text{real}}$ and by effects the simulator cannot represent at all [@zhao2020sim2realsurvey].

Three families of remedies follow.

**1. System identification** estimates $\xi$ from real data: $\hat\xi = \arg\min_\xi \sum_t \|\mathbf{x}_{t+1}^{\text{real}} - f_{\text{sim}}(\mathbf{x}_t^{\text{real}}, \mathbf{u}_t; \xi)\|^2$. It reduces the gap for modelled parameters only.

**2. Domain randomization (DR)** trains over a *distribution* of simulators:

$$\pi^\star_{\text{DR}} = \arg\max_\pi\ \mathbb{E}_{\xi \sim P(\xi)}\big[J(\pi; \xi)\big].$$ {#eq:dr}

*Derivation of the idea.* Suppose the real parameters are unknown but plausibly drawn from $P(\xi)$. Then [@eq:dr] maximizes the expected real performance under that belief: it is a Bayesian (average-case) robust design. If $P$ is wide enough that $\xi_{\text{real}}$ is "just another sample", the policy cannot rely on any feature that varies across $P$, and must use invariant cues. A more conservative variant maximizes a worst case or a lower quantile, $\max_\pi \min_{\xi \in \Xi} J(\pi; \xi)$, at the cost of performance on typical conditions. Tobin et al. randomized textures, lighting and camera positions to train an object detector purely in simulation that localized real objects to about 1.5 cm [@tobin2017dr]; Peng et al. randomized dynamics to transfer manipulation policies [@peng2018dynrand]. OpenAI's Rubik's-cube work used *automatic* domain randomization, progressively widening the ranges as the policy succeeded [@openai2019rubik]. [@fig:sim2real] summarizes the pipeline.

![Sim-to-real pipeline with domain randomization: randomized simulators train a policy, evaluation in held-out simulators and then in staged real tests closes the loop, and real data recalibrates the randomization ranges. Source: author, after [@tobin2017dr; @peng2018dynrand].](../figures/out/fig8_1_sim2real.png){#fig:sim2real width=100%}

**3. Adaptation.** Instead of being invariant to $\xi$, the policy can *infer* it. **Rapid Motor Adaptation (RMA)** trains a base policy with privileged access to environment parameters encoded as an extrinsics vector $\mathbf{e}_t$; an adaptation module then learns to estimate $\mathbf{e}_t$ from the recent history of states and actions, so the deployed policy adapts online. RMA was trained entirely in simulation and deployed on an A1 quadruped without fine-tuning [@kumar2021rma]. **Domain adaptation** methods align feature distributions between simulated and real images, e.g., with adversarial losses [@zhao2020sim2realsurvey].

```{#lst:dr .python caption="Domain randomization loop (illustrative pseudocode)."}
ranges = {"friction": (0.5, 1.2), "mass_scale": (0.8, 1.2),
          "latency_ms": (0, 40), "light": (0.3, 1.5), "cam_jitter_deg": (0, 3)}
for it in range(N):
    envs = [make_env(**{k: uniform(*v) for k, v in ranges.items()}) for _ in range(E)]
    update_policy(policy, rollouts(envs, policy))       # e.g., PPO, Eq. (6.3)
    if it % K == 0:
        report(eval_on_held_out_ranges(policy))         # do not evaluate on training ranges only
```

## Evaluating sim-to-real transfer {#sec:sim2real-eval}

A credible protocol: (i) fix success criteria and the real test set *before* the experiment; (ii) report simulation and real success on the same tasks, with numbers of trials and confidence intervals (Chapter [-@sec:eval]); (iii) ablate randomization factors to show which matter; (iv) test out-of-range conditions to find the boundary; (v) report failures with videos or logs. SimplerEnv proposes simulated evaluation environments whose policy rankings correlate with real-world evaluation, which is a way to check that a simulator is *useful for decisions* rather than realistic-looking [@li2024simpler].

## Synthetic data pipelines {#sec:synthetic}

For perception, synthetic data pipelines (i) assemble scenes from asset libraries (often in OpenUSD), (ii) randomize content and appearance, (iii) render images with perfect labels (boxes, masks, depth, poses), and (iv) mix synthetic with a smaller set of real labelled images. Generative world models are increasingly used to diversify appearance of rendered or recorded data [@nvidia2025cosmos]. Validation must always be on real data from the target cameras.

## Key takeaways {.unnumbered}

- Simulation enables greenfield design, continuous improvement, contingency planning and agility, and massively parallel learning.
- A digital twin is defined by its synchronization contract; lag is bounded, never zero.
- Domain randomization is average-case robust optimization over simulator parameters ([@eq:dr]); adaptation (RMA) infers them online.
- Evaluate transfer with pre-registered criteria, confidence intervals and ablations.

## Common pitfalls {.unnumbered}

- Randomizing everything widely, producing a timid policy that is mediocre everywhere.
- Forgetting to randomize latency and sensor noise.
- Calling a 3-D model a twin without a synchronization contract.

## Review questions {.unnumbered}

1. *State the DR objective.* $\max_\pi \mathbb{E}_{\xi \sim P}[J(\pi; \xi)]$.
2. *Difference between DR and system identification?* Invariance over a range vs estimating the true parameters.
3. *What does RMA's adaptation module estimate?* An extrinsics vector from recent state–action history.
4. *Why is "no lag" incorrect for a twin?* Sensing, transport and processing take time.
5. *What does FMI standardize?* Exchange and co-simulation of models as FMUs.
6. *How does SimplerEnv judge a simulator?* By correlation of policy rankings with real evaluation.

## Suggested readings {.unnumbered}

Tobin et al. [@tobin2017dr]; Peng et al. [@peng2018dynrand]; Kumar et al. [@kumar2021rma]; Zhao et al. survey [@zhao2020sim2realsurvey]; Tao et al. on digital twins [@tao2019dtindustry].
