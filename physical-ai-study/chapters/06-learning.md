# Learning for Control {#sec:learning}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) explain behaviour cloning, why its errors compound, and how DAgger fixes this; (2) state the inverse-RL and adversarial imitation ideas; (3) derive the policy-gradient theorem and the PPO and SAC objectives; (4) explain offline RL and distributional shift; (5) formulate safe RL with constrained MDPs, control barrier functions and shielding; (6) discuss reward design and RL fine-tuning of large policies.
:::

## Imitation learning {#sec:il}

The course summarizes three learning modes: by demonstration, by trial and error (reinforcement), and from simulation. This chapter formalizes the first two; Chapter [-@sec:sim] covers the third.

### Behaviour cloning

Given demonstrations $\mathcal{D} = \{(o_i, a_i)\}$ from an expert policy $\pi^*$, **behaviour cloning (BC)** fits $\pi_\theta$ by supervised learning:

$$\theta^\star = \arg\max_\theta \sum_{(o, a) \in \mathcal{D}} \log \pi_\theta(a \mid o).$$ {#eq:bc}

ALVINN trained a neural network to steer a vehicle from camera images in this way in the late 1980s [@pomerleau1989alvinn]. VLAs trained on teleoperation data (Chapter [-@sec:vla]) are, at their core, large behaviour-cloning models.

**Compounding errors.** BC trains on states visited by the expert, but at test time the learner visits states induced by its *own* actions. A small mistake leads to an unfamiliar state, where mistakes are more likely. Ross et al. formalized this: if the learner errs with probability $\varepsilon$ on the expert's distribution, the expected cost over horizon $T$ can grow as $O(\varepsilon T^2)$, rather than $O(\varepsilon T)$ for a learner trained on its own distribution [@ross2011dagger]. Intuitively, an error at step $t$ can cost up to the remaining $T - t$ steps, and summing over $t$ gives the quadratic term.

### DAgger

**Dataset Aggregation (DAgger)** [@ross2011dagger] collects data on the learner's distribution:

```{#lst:dagger .python caption="DAgger (pseudocode, after Ross et al., 2011)."}
D = expert_demos()
pi = train_bc(D)
for i in range(N):
    beta = 0.5 ** i                            # mixing with the expert, decaying
    traj = rollout(mix(pi, expert, beta))      # visit states the learner reaches
    D += [(o, expert.label(o)) for o in traj.obs]  # expert labels those states
    pi = train_bc(D)                           # retrain on the aggregate
```

DAgger achieves error linear in $T$ under the paper's assumptions [@ross2011dagger]. Its practical cost is an expert who can label arbitrary states; in robotics this is approximated by human interventions during deployment (the operator takes over and the corrected segment is added to the data), which also matches the escalation mode of the governance model in Chapter [-@sec:safety].

### Inverse RL and adversarial imitation

**Inverse reinforcement learning (IRL)** infers a reward function under which the expert's behaviour is optimal [@ng2000irl]. The problem is ill-posed (the zero reward makes every policy optimal), so methods add assumptions such as margins or maximum entropy. **GAIL** avoids recovering the reward explicitly: a discriminator learns to distinguish expert from learner state–action pairs, and the learner is trained with RL to fool it [@ho2016gail].

## Reinforcement learning {#sec:rl}

Recall the MDP and return from [@eq:mdp] and [@eq:return]. The objective is $J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[G(\tau)]$, where $\tau = (s_0, a_0, \dots)$ and $p_\theta(\tau) = \rho_0(s_0)\prod_t \pi_\theta(a_t \mid s_t) T(s_{t+1} \mid s_t, a_t)$.

### The policy-gradient theorem

**Step 1 (log-derivative trick).** $\nabla_\theta J = \int G(\tau)\nabla_\theta p_\theta(\tau)\,d\tau = \int G(\tau)\, p_\theta(\tau)\nabla_\theta \log p_\theta(\tau)\, d\tau$, since $\nabla p = p \nabla \log p$.

**Step 2 (dynamics drop out).** $\log p_\theta(\tau) = \log\rho_0(s_0) + \sum_t[\log \pi_\theta(a_t \mid s_t) + \log T(s_{t+1} \mid s_t, a_t)]$; only the policy terms depend on $\theta$. Hence

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau}\Big[\sum_{t} \nabla_\theta \log \pi_\theta(a_t \mid s_t)\, G(\tau)\Big].$$

This is REINFORCE [@williams1992reinforce]. The model of the environment is not needed: the gradient can be estimated from sampled trajectories.

**Step 3 (causality and baselines).** An action at time $t$ cannot affect rewards before $t$, so $G(\tau)$ can be replaced by the reward-to-go $G_t$. Subtracting any baseline $b(s_t)$ leaves the expectation unchanged because $\mathbb{E}_{a \sim \pi}[\nabla_\theta \log \pi_\theta(a \mid s)] = \nabla_\theta \sum_a \pi_\theta(a \mid s) = \nabla_\theta 1 = 0$. Choosing $b = V^\pi$ gives the advantage form [@sutton1999pg]:

$$\nabla_\theta J(\theta) = \mathbb{E}\Big[\sum_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\, A^\pi(s_t, a_t)\Big], \qquad A^\pi(s, a) = Q^\pi(s, a) - V^\pi(s).$$ {#eq:pg}

Advantages are estimated in practice with **generalized advantage estimation (GAE)**: with TD residuals $\delta_t = r_t + \gamma V(s_{t+1}) - V(s_t)$, $\hat A_t = \sum_{l \ge 0}(\gamma\lambda)^l\delta_{t+l}$, where $\lambda \in [0, 1]$ trades bias for variance [@schulman2016gae].

### PPO

Large policy updates can collapse performance. **Proximal Policy Optimization (PPO)** reuses a batch for several epochs while keeping the new policy close to the old one with a clipped surrogate [@schulman2017ppo]. With ratio $\rho_t(\theta) = \pi_\theta(a_t \mid s_t)/\pi_{\theta_\text{old}}(a_t \mid s_t)$:

$$\mathcal{L}^{\text{CLIP}}(\theta) = \mathbb{E}_t\big[\min\big(\rho_t(\theta)\hat A_t,\ \mathrm{clip}(\rho_t(\theta), 1-\epsilon, 1+\epsilon)\hat A_t\big)\big].$$ {#eq:ppo}

If $\hat A_t > 0$, the objective stops rewarding increases of $\rho_t$ beyond $1 + \epsilon$; if $\hat A_t < 0$, it stops rewarding decreases below $1 - \epsilon$. The minimum makes the objective a pessimistic bound. PPO with massively parallel simulation is the default for locomotion policies trained in Isaac-based simulators [@makoviychuk2021isaacgym].

### SAC

**Soft Actor-Critic (SAC)** is off-policy and maximizes reward plus policy entropy, $J(\pi) = \sum_t \mathbb{E}[r_t + \alpha\mathcal{H}(\pi(\cdot \mid s_t))]$ [@haarnoja2018sac]. The soft Q-function is trained toward $y = r + \gamma\big(\min_{i} Q_{\bar\phi_i}(s', a') - \alpha\log\pi(a' \mid s')\big)$ with $a' \sim \pi(\cdot \mid s')$, and the policy minimizes $\mathbb{E}_{s, a \sim \pi}[\alpha \log\pi(a \mid s) - Q(s, a)]$ using the reparameterization trick. The entropy term encourages exploration and robustness; replaying past data makes it more sample-efficient than PPO, which matters on real hardware.

## Offline RL {#sec:offline}

**Offline RL** learns from a fixed dataset without interaction [@levine2020offline]. The core difficulty is **distributional shift**: the Bellman backup queries $Q(s', a')$ for actions the dataset never contains, and errors in those values are exploited by maximization. **Conservative Q-Learning (CQL)** adds a regularizer that pushes down Q-values of actions sampled from the learned policy and pushes up those of dataset actions, yielding a lower bound on the policy's value [@kumar2020cql]. Offline RL is attractive for smart environments, where logs of operations exist but exploration on the real floor is unsafe.

## Safe RL {#sec:saferl}

**Constrained MDPs (CMDPs)** add cost functions $C_i$ with limits $d_i$ [@altman1999cmdp]:

$$\max_\pi J_R(\pi) \quad \text{s.t.} \quad J_{C_i}(\pi) = \mathbb{E}_\pi\Big[\sum_t \gamma^t C_i(s_t, a_t)\Big] \le d_i.$$ {#eq:cmdp}

A common solution uses the Lagrangian $\mathcal{L}(\pi, \boldsymbol\lambda) = J_R(\pi) - \sum_i \lambda_i (J_{C_i}(\pi) - d_i)$, alternating policy ascent and multiplier ascent ($\lambda_i \leftarrow \max(0, \lambda_i + \eta(J_{C_i} - d_i))$). **CPO** gives approximate constraint satisfaction during each update via a trust-region formulation [@achiam2017cpo]. CMDPs constrain *expected* costs; they do not guarantee that no single episode violates a limit.

**Control barrier functions (CBFs)** give instantaneous guarantees for control-affine systems $\dot{\mathbf{x}} = f(\mathbf{x}) + g(\mathbf{x})\mathbf{u}$. Define the safe set $\mathcal{C} = \{\mathbf{x} : h(\mathbf{x}) \ge 0\}$. If the input satisfies

$$\dot h(\mathbf{x}, \mathbf{u}) = \nabla h(\mathbf{x})^\top\big(f(\mathbf{x}) + g(\mathbf{x})\mathbf{u}\big) \ge -\alpha\big(h(\mathbf{x})\big)$$ {#eq:cbf}

for an extended class-$\mathcal{K}$ function $\alpha$, then $\mathcal{C}$ is forward invariant [@ames2019cbf]. A **safety filter** solves a small quadratic program at every control step, $\mathbf{u}^\star = \arg\min_\mathbf{u} \|\mathbf{u} - \mathbf{u}_{\text{RL}}\|^2$ subject to [@eq:cbf], minimally modifying the learned action. Example: for a robot that must keep distance $d_{\min}$ from a person, $h = \|\mathbf{p}_{\text{robot}} - \mathbf{p}_{\text{human}}\|^2 - d_{\min}^2$. The guarantee holds only for the model and state estimate used; perception errors break it (Chapter [-@sec:perception]).

**Shielding** monitors actions against a formal specification (e.g., in temporal logic) and replaces unsafe actions [@alshiekh2018shield]. Both CBFs and shields belong to the runtime-assurance family discussed in Chapter [-@sec:safety].

## Reward design and RL fine-tuning of large policies {#sec:reward}

Rewards are specifications, and RL optimizes exactly what is specified. Amodei et al. catalogued failure modes including **reward hacking**, negative side effects and unsafe exploration [@amodei2016concrete]. Practical rules: prefer sparse task-success rewards plus a few shaped terms with physical meaning; log every reward component; and test for hacking with adversarial evaluation. RL is increasingly used to fine-tune pre-trained imitation policies and VLAs, starting from a BC prior and improving success with on-robot or simulated rollouts; the prior keeps exploration safe and sample counts manageable.

## Key takeaways {.unnumbered}

- BC is supervised learning on demonstrations; its errors compound as $O(\varepsilon T^2)$, and DAgger-style interventions fix this.
- The policy gradient requires no environment model ([@eq:pg]); PPO stabilizes it with clipping, SAC adds entropy and off-policy reuse.
- Offline RL must handle distributional shift (CQL).
- Safe RL ranges from expected-cost constraints (CMDP) to instantaneous guarantees (CBF safety filters) whose validity depends on the model and perception.

## Common pitfalls {.unnumbered}

- Shaping rewards until the agent does something that looks right in simulation.
- Assuming a CMDP solution never violates the constraint in an episode.
- Treating a CBF guarantee as valid under perception uncertainty.

## Review questions {.unnumbered}

1. *Why does BC suffer compounding errors?* Training and test state distributions differ.
2. *Why do the dynamics vanish from the policy gradient?* They do not depend on $\theta$ ([@eq:pg], Step 2).
3. *Why does a baseline not bias the gradient?* The expectation of the score function is zero.
4. *What does PPO's clipping prevent?* Large policy changes from a single batch.
5. *What problem does CQL address?* Overestimation of out-of-distribution actions.
6. *What is $h$ for a minimum-distance constraint?* $\|\mathbf{p}_r - \mathbf{p}_h\|^2 - d_{\min}^2$.

## Suggested readings {.unnumbered}

Sutton and Barto [@sutton2018rl]; Ross et al. [@ross2011dagger]; Schulman et al. [@schulman2017ppo]; Levine et al. [@levine2020offline]; Ames et al. [@ames2019cbf].
