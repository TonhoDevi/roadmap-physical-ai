# Control, Planning and Systems Engineering {#sec:control}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) use homogeneous transforms and the manipulator equation; (2) design and discretize a PID loop, and state the LQR and MPC problems; (3) explain impedance control for contact; (4) choose between sampling-based planning and trajectory optimization; (5) design a ROS 2 system with appropriate QoS, real-time partitioning and an end-to-end latency budget; (6) apply observability and MLOps practices to physical systems.
:::

## Kinematics and dynamics in one page {#sec:kinematics}

A rigid-body pose is a homogeneous transform $\mathbf{T} = \begin{pmatrix}\mathbf{R} & \mathbf{p}\\ \mathbf{0}^\top & 1\end{pmatrix} \in SE(3)$, with $\mathbf{R} \in SO(3)$ ($\mathbf{R}^\top\mathbf{R} = \mathbf{I}$, $\det\mathbf{R} = 1$). **Forward kinematics** maps joint angles $\mathbf{q}$ to the end-effector pose, $\mathbf{T}_{ee} = \mathbf{T}_1(q_1)\cdots\mathbf{T}_n(q_n)$; the **Jacobian** $\mathbf{J}(\mathbf{q})$ maps joint velocities to end-effector twist, $\mathcal{V} = \mathbf{J}(\mathbf{q})\dot{\mathbf{q}}$ [@lynch2017modern]. **Inverse kinematics** inverts this numerically, e.g., by damped least squares $\Delta\mathbf{q} = \mathbf{J}^\top(\mathbf{J}\mathbf{J}^\top + \mu^2\mathbf{I})^{-1}\mathbf{e}$, which stays bounded near singularities where $\mathbf{J}$ loses rank. The **manipulator equation** is

$$\mathbf{M}(\mathbf{q})\ddot{\mathbf{q}} + \mathbf{C}(\mathbf{q}, \dot{\mathbf{q}})\dot{\mathbf{q}} + \mathbf{g}(\mathbf{q}) = \boldsymbol\tau + \mathbf{J}^\top(\mathbf{q})\mathbf{F}_{\text{ext}},$$ {#eq:manipulator}

with inertia matrix $\mathbf{M}$, Coriolis/centrifugal terms $\mathbf{C}$, gravity $\mathbf{g}$, joint torques $\boldsymbol\tau$ and external wrench $\mathbf{F}_{\text{ext}}$ [@siciliano2009robotics]. A VLA usually outputs end-effector targets; everything below it is classical control.

## Feedback control {#sec:feedback}

### PID

With error $e(t) = r(t) - y(t)$, the PID law is $u(t) = K_p e + K_i\int_0^t e\,d\tau + K_d\,\dot e$ [@astrom2021feedback]. Discretized at period $\Delta t$:

$$u_k = K_p e_k + K_i \Delta t \sum_{j \le k} e_j + K_d \frac{e_k - e_{k-1}}{\Delta t}.$$ {#eq:pid}

```{#lst:pid .python caption="Discrete PID with anti-windup and derivative on measurement (illustrative)."}
class PID:
    def __init__(self, kp, ki, kd, dt, u_min, u_max):
        self.kp, self.ki, self.kd, self.dt = kp, ki, kd, dt
        self.u_min, self.u_max = u_min, u_max
        self.i, self.y_prev = 0.0, None
    def step(self, r, y):
        e = r - y
        d = 0.0 if self.y_prev is None else -(y - self.y_prev) / self.dt  # avoids setpoint kick
        self.y_prev = y
        u = self.kp * e + self.i + self.kd * d
        if self.u_min < u < self.u_max:          # integrate only when not saturated
            self.i += self.ki * e * self.dt
        return min(max(u, self.u_min), self.u_max)
```

Pitfalls are integrator wind-up under saturation, noisy derivatives (filter them) and, critically for learned systems, running the loop with variable $\Delta t$ (Chapter [-@sec:foundations], [@sec:time]).

### LQR

For linear dynamics $\mathbf{x}_{k+1} = \mathbf{A}\mathbf{x}_k + \mathbf{B}\mathbf{u}_k$ and cost $\sum_k(\mathbf{x}_k^\top\mathbf{Q}_x\mathbf{x}_k + \mathbf{u}_k^\top\mathbf{R}_u\mathbf{u}_k)$, guess a quadratic value function $V(\mathbf{x}) = \mathbf{x}^\top\mathbf{P}\mathbf{x}$ and apply the Bellman equation: $\mathbf{x}^\top\mathbf{P}\mathbf{x} = \min_\mathbf{u}[\mathbf{x}^\top\mathbf{Q}_x\mathbf{x} + \mathbf{u}^\top\mathbf{R}_u\mathbf{u} + (\mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u})^\top\mathbf{P}(\mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u})]$. Setting the gradient in $\mathbf{u}$ to zero gives $\mathbf{u} = -\mathbf{K}\mathbf{x}$ with

$$\mathbf{K} = (\mathbf{R}_u + \mathbf{B}^\top\mathbf{P}\mathbf{B})^{-1}\mathbf{B}^\top\mathbf{P}\mathbf{A}, \qquad \mathbf{P} = \mathbf{Q}_x + \mathbf{A}^\top\mathbf{P}\mathbf{A} - \mathbf{A}^\top\mathbf{P}\mathbf{B}\,\mathbf{K},$$ {#eq:lqr}

the discrete algebraic Riccati equation [@astrom2021feedback]. LQR is optimal for its model and cost, but it ignores constraints.

### MPC

**Model predictive control** solves, at every step, a finite-horizon constrained optimization from the current state estimate and applies only the first action [@rawlings2017mpc]:

$$\min_{\mathbf{u}_{0:N-1}} \sum_{k=0}^{N-1}\ell(\mathbf{x}_k, \mathbf{u}_k) + \ell_f(\mathbf{x}_N) \ \ \text{s.t.}\ \ \mathbf{x}_{k+1} = f(\mathbf{x}_k, \mathbf{u}_k),\ \mathbf{x}_k \in \mathcal{X},\ \mathbf{u}_k \in \mathcal{U},\ \mathbf{x}_0 = \hat{\mathbf{x}}_t.$$ {#eq:mpc}

Receding-horizon execution makes MPC a natural partner for learned models: a world model (Chapter [-@sec:worldmodels]) can supply $f$, and constraints encode safety. Diffusion Policy's receding-horizon execution of action chunks is the same idea applied to learned policies [@chi2023diffusionpolicy].

### Impedance control

In contact, controlling position rigidly causes large forces from small errors. **Impedance control** prescribes the dynamic relationship between motion error and force, making the end effector behave like a mass–spring–damper [@hogan1985impedance]:

$$\mathbf{F} = \mathbf{K}_s(\mathbf{x}_d - \mathbf{x}) + \mathbf{D}(\dot{\mathbf{x}}_d - \dot{\mathbf{x}}) + \mathbf{M}_d(\ddot{\mathbf{x}}_d - \ddot{\mathbf{x}}).$$ {#eq:impedance}

Low stiffness $\mathbf{K}_s$ yields compliant, safer contact; this is also how power and force limiting for collaborative robots is realized in practice (Chapter [-@sec:safety]).

## Motion planning {#sec:planning}

**Sampling-based planners** search configuration space by random sampling and collision checking. RRT grows a tree toward random samples; **RRT\*** and PRM\* add rewiring so that the solution cost converges to the optimum as samples increase (asymptotic optimality) [@karaman2011rrtstar; @lavalle2006planning]. **Trajectory optimization** instead minimizes a cost (smoothness, time, effort) over a discretized trajectory subject to dynamics and collision constraints; it produces smooth motions but can get stuck in local minima. A common pattern is to sample a feasible path and then optimize it. Learned policies and planners are complementary: the planner guarantees collision-free geometry where models exist; the policy handles contact and perception-heavy steps.

## The software stack: ROS 2 for back-end developers {#sec:ros2}

**ROS 2** is the de-facto middleware for robot software [@macenski2022ros2]. Its abstractions map well to back-end concepts ([@tbl:ros-backend]).

Table: ROS 2 concepts mapped to back-end concepts (analogy; semantics differ in the details noted). {#tbl:ros-backend}

| ROS 2 | Back-end analogue | Notes |
|---|---|---|
| Node | Microservice / process | Several nodes can share a process (components) |
| Topic (pub/sub) | Message broker topic | Peer-to-peer over DDS, no central broker |
| Service | Synchronous RPC | Avoid in control loops |
| Action | Long-running job with feedback and cancel | Navigation goals, grasps |
| Message (.msg/IDL) | Schema / protobuf | Strongly typed, versioned with packages |
| QoS profile | Delivery guarantees | Reliability, durability, history depth, deadline |
| Parameters | Configuration | Dynamic reconfiguration |
| Launch files | Deployment descriptors | Compose nodes and configuration |
| rosbag2 | Event log / replay | Essential for debugging and data collection |
| tf2 | Coordinate-frame service | Time-stamped transform tree |

ROS 2 uses the **Data Distribution Service (DDS)**, an OMG standard for data-centric publish–subscribe [@omg_dds]. QoS choices matter: high-rate sensor streams usually use *best effort* with a shallow history (a late camera frame is useless), commands and configuration use *reliable*, and late-joining nodes receive the last map with *transient local* durability.

**Real-time constraints.** A control loop has hard or firm deadlines; a perception model has soft ones. Separate them: run motor control on a real-time kernel, microcontroller or vendor controller at a fixed rate, and let the learned policy send setpoints asynchronously with a watchdog that commands a safe stop if setpoints are late. Never let garbage collection, logging or network retries sit in the control path.

### End-to-end latency budget

Latency from photon to motion is the sum of stages; [@tbl:latency] is an illustrative budget for a manipulator driven by a VLA on an edge GPU.

Table: Illustrative end-to-end latency budget (assumed values for a design exercise, not measurements). {#tbl:latency}

| Stage | Budget (ms) | Notes |
|---|---|---|
| Camera exposure + readout | 15 | 60 fps sensor |
| Transport + decode | 5 | Shared memory, zero-copy |
| Pre-processing | 5 | Resize, normalize on GPU |
| Policy inference | 80 | Quantized VLA producing a chunk |
| Post-processing + safety filter | 2 | Limits, CBF/QP ([@eq:cbf]) |
| Command to controller | 3 | Fieldbus or vendor API |
| **Total** | **110** | With chunk $H = 8$ at 50 Hz, budget is 160 ms |

**Edge vs cloud.** Control loops and safety functions must run at the edge; cloud round trips add tens to hundreds of milliseconds with unbounded tails. The cloud suits fleet learning, simulation, analytics and model training. A useful rule: anything whose failure can hurt someone within one second runs locally and degrades safely when the network is down.

## Observability and MLOps for physical systems {#sec:mlops}

Sculley et al. observed that the ML model is a small part of a production ML system and that data dependencies, feedback loops and configuration create "hidden technical debt" [@sculley2015debt]. Physical systems add hardware versions, calibration state and the physical world itself. Practices that transfer from back-end engineering:

- **Tracing across the loop.** Propagate a correlation ID from sensor frame to command; record per-stage latencies (as in [@tbl:latency]) as histograms, and alert on tails (p99), not means.
- **Recording.** Keep rosbag2/MCAP recordings of incidents with synchronized sensors, model version and configuration so that any failure can be replayed offline.
- **Versioning.** Version models, datasets, calibration files and robot firmware together; a deployment is the tuple.
- **Staged rollout.** Simulation regression suite → shadow mode (policy runs but does not act; outputs compared to the incumbent) → canary on one cell → fleet, with automatic rollback criteria. This is the "evidence gate" idea of Chapter [-@sec:safety].
- **Data flywheel.** Interventions, failures and near misses are the most valuable training data; route them to labeling and retraining.

## Key takeaways {.unnumbered}

- Learned policies sit on top of classical kinematics, dynamics and feedback control, which remain responsible for stability and contact safety.
- PID, LQR and MPC trade simplicity, optimality and constraint handling; impedance control governs contact.
- ROS 2 maps well to back-end abstractions, but QoS, real-time partitioning and watchdogs are specific to physical systems.
- Budget latency end to end and monitor tails; deploy with shadow mode, canaries and rollback.

## Common pitfalls {.unnumbered}

- Placing a cloud call or a GPU model in a hard real-time loop.
- Reliable QoS on high-rate camera topics, building queues of stale frames.
- Versioning the model but not the calibration and firmware.

## Review questions {.unnumbered}

1. *Why use damped least squares for IK?* Bounded steps near singularities.
2. *What does derivative-on-measurement avoid?* Spikes when the setpoint jumps.
3. *What does MPC add over LQR?* Explicit constraints and nonlinear models, solved online.
4. *What does low impedance stiffness buy?* Lower contact forces for a given error.
5. *Which QoS suits a 30 Hz camera topic?* Best effort, shallow history.
6. *Name the stages of a safe rollout.* Simulation regression, shadow, canary, fleet, with rollback.

## Suggested readings {.unnumbered}

Lynch and Park [@lynch2017modern]; Åström and Murray [@astrom2021feedback]; Rawlings et al. [@rawlings2017mpc]; Macenski et al. on ROS 2 [@macenski2022ros2]; Sculley et al. [@sculley2015debt].
