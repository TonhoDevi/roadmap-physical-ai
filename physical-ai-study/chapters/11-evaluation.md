# Evaluation and Benchmarks {#sec:eval}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) describe the main manipulation and embodied-AI benchmarks and what they measure; (2) choose metrics for perception, tracking and task success; (3) compute and report confidence intervals for success rates and aggregate results across seeds; (4) design a sim-plus-real evaluation; (5) read a robotics paper critically, recognizing cherry-picked demonstrations.
:::

## Benchmarks {#sec:benchmarks}

Table: Benchmarks for robot learning and embodied AI (descriptions from the primary sources). {#tbl:benchmarks}

| Benchmark | What it tests | Scale | Source |
|---|---|---|---|
| LIBERO | Lifelong / multitask manipulation; knowledge transfer (spatial, object, goal, long-horizon suites) | 4 suites, 130 tasks | [@liu2023libero] |
| CALVIN | Long-horizon language-conditioned manipulation; chains of instructions | 4 environments (A–D), 34 tasks, 5-instruction chains | [@mees2022calvin] |
| SimplerEnv | Simulated evaluation of real-robot policies (Google robot, WidowX) designed to correlate with real performance | Several task sets | [@li2024simpler] |
| Meta-World | Multi-task and meta-RL manipulation with a Sawyer arm | 50 tasks | [@yu2019metaworld] |
| RLBench | Vision-guided manipulation with demonstrations | 100 tasks | [@james2020rlbench] |
| ManiSkill3 | GPU-parallel manipulation simulation and benchmarks | Many tasks; 10–1000x faster simulation reported | [@tao2024maniskill3] |
| BEHAVIOR-1K | Household activities in realistic simulation | 1,000 activities, 50 scenes, >9,000 objects | [@li2022behavior1k] |
| MOTChallenge | Multi-object tracking (pedestrians) | Several datasets and metrics | [@dendorfer2021motchallenge] |
| DukeMTMC measures (IDF1) | Multi-camera multi-target tracking | Identity-based metrics | [@ristani2016mtmc] |

Benchmarks answer narrow questions. LIBERO's near-saturation by recent methods (e.g., 97.1% average for OpenVLA-OFT [@kim2025oft]) means that differences at the top are within noise and say little about real-world capability.

## Metrics {#sec:metrics}

- **Task success rate** $\hat p = k/n$ over $n$ trials: the default for manipulation. Define success precisely (final state, time limit, allowed retries).
- **Progress metrics**: number of consecutive subtasks completed (CALVIN-style), partial credit, time to completion.
- **Safety metrics**: collisions, force-limit violations, interventions per hour, near misses.
- **Perception**: precision/recall and mean average precision for detection; calibration (ECE, [@sec:uncertainty]).
- **Tracking**: MOTA, IDF1 (identity-preserving F1) and HOTA; MTMC needs identity-based measures across cameras [@ristani2016mtmc; @dendorfer2021motchallenge].
- **System**: latency percentiles, throughput, uptime, energy per task, cost per task.

## Statistical rigour {#sec:stats}

Robot experiments are expensive, so samples are small and uncertainty is large. A success rate measured on 20 trials needs an interval. The normal (Wald) interval $\hat p \pm z\sqrt{\hat p(1 - \hat p)/n}$ is unreliable for small $n$ or $\hat p$ near 0 or 1 (it gives zero width when $\hat p = 1$). The **Wilson score interval** inverts the score test [@wilson1927]:

$$\frac{\hat p + \frac{z^2}{2n}}{1 + \frac{z^2}{n}} \ \pm\ \frac{z}{1 + \frac{z^2}{n}}\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}.$$ {#eq:wilson}

**Derivation sketch.** The score test accepts $p$ when $|\hat p - p| \le z\sqrt{p(1-p)/n}$. Squaring gives a quadratic inequality in $p$: $(1 + z^2/n)p^2 - (2\hat p + z^2/n)p + \hat p^2 \le 0$. Its roots, from the quadratic formula, are exactly [@eq:wilson].

**Worked example.** 17 successes in 20 trials, $z = 1.96$: $\hat p = 0.85$, and the 95% Wilson interval is approximately $[0.64, 0.95]$ ([@lst:wilson]). A competing method with 19/20 has interval $[0.76, 0.99]$; the intervals overlap heavily, so "85% vs 95%" is not evidence of a difference.

```{#lst:wilson .python caption="Wilson interval (tested; code/wilson.py)."}
from math import sqrt

def wilson(k, n, z=1.96):
    p = k / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    half = z / denom * sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return center - half, center + half

print([round(v, 3) for v in wilson(17, 20)])   # [0.64, 0.948]
print([round(v, 3) for v in wilson(19, 20)])   # [0.764, 0.991]
```

**Comparing two policies.** Prefer paired designs (same initial conditions for both policies) and report the difference with its interval. **Seeds.** For learning algorithms, run several training seeds; Henderson et al. showed that seeds and implementation details can change conclusions in deep RL [@henderson2018matters]. Agarwal et al. recommend reporting interval estimates with stratified bootstrap, interquartile mean (IQM) and performance profiles instead of point estimates over few runs [@agarwal2021precipice].

## Simulation versus real evaluation {#sec:simreal-eval}

Simulation allows thousands of trials but measures a proxy; real tests measure the target but are few. A combined protocol: use simulation for regression testing and ablations, SimplerEnv-style simulated evaluation to rank candidates when its correlation with real results has been established [@li2024simpler], and a pre-registered real test set (objects, positions, lighting, distractors) for final claims. Report the sim–real gap explicitly.

## Reading a robotics paper critically {#sec:critical}

The course's screening question applies to papers as well as videos: *is this predefined behaviour or is the robot generalizing?* A checklist:

1. **Trials and intervals.** How many trials per task? Are intervals reported ([@eq:wilson])?
2. **Selection.** Are tasks, objects and initial conditions chosen before the experiments? Are failures shown?
3. **Baselines.** Are baselines tuned with similar effort and data?
4. **Novelty of test conditions.** Are test objects, scenes and instructions unseen in training? What exactly is "unseen"?
5. **Autonomy.** Is the video at real speed? Is there teleoperation or scripting? Are resets manual?
6. **Embodiment and setup.** Robot, cameras, control rate, compute; would it run on your hardware?
7. **Data.** How many demonstrations, collected how, and how much did the evaluation tasks overlap with them?
8. **Source type.** Peer-reviewed paper, preprint, technical report or vendor blog? (This study labels them.)

::: {.callout-warning}
**Common pitfall.** Judging by demo videos. A scripted routine can look more impressive than a model attempting a novel task slowly and clumsily, yet the latter is the bigger advance (course).
:::

## Key takeaways {.unnumbered}

- Benchmarks are narrow; saturated benchmarks no longer discriminate.
- Always report trials, definitions of success and intervals; Wilson for proportions, bootstrap/IQM across seeds.
- Combine simulation for breadth with pre-registered real tests for claims.
- Read papers and demos with the generalization question in mind.

## Common pitfalls {.unnumbered}

- Reporting 100% on 10 trials as if certain (Wilson 95%: [0.72, 1.0]).
- Comparing numbers across papers with different protocols.
- Tuning on the test set.

## Review questions {.unnumbered}

1. *Why does the Wald interval fail at $\hat p = 1$?* Its width is zero.
2. *Derive the Wilson interval's origin.* Solve the squared score-test inequality for $p$.
3. *Do 17/20 and 19/20 differ significantly?* Not on these data; intervals overlap heavily.
4. *What does IQM offer over the mean?* Robustness to outlier runs with good statistical efficiency.
5. *What makes SimplerEnv different from other simulators?* It is validated by correlation with real rankings.
6. *Name three checks for a demo video.* Real speed, teleoperation/scripting, failures and resets shown.

## Suggested readings {.unnumbered}

Agarwal et al. [@agarwal2021precipice]; Henderson et al. [@henderson2018matters]; Li et al., SimplerEnv [@li2024simpler]; Liu et al., LIBERO [@liu2023libero].
