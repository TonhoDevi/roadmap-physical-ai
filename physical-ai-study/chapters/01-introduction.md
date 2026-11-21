# Notation {.unnumbered}

The symbols below are used consistently throughout. Bold lower-case letters denote vectors and bold upper-case letters matrices.

| Symbol | Meaning |
|---|---|
| $t \in \{0,1,\dots\}$; $\Delta t$; $f = 1/\Delta t$ | discrete time step; sampling period; loop rate |
| $s_t \in \mathcal{S}$ | true environment state |
| $o_t \in \mathcal{O}$ | observation |
| $a_t \in \mathcal{A}$ | action (control command) |
| $\ell$ | natural-language instruction or goal |
| $r_t = r(s_t, a_t)$ | reward |
| $c_i(s,a)$, $d_i$ | $i$-th constraint cost and its budget (constrained MDP) |
| $\gamma \in [0,1)$ | discount factor |
| $P(s' \mid s, a)$ | transition model |
| $Z(o \mid s)$ | observation model (POMDP) |
| $\rho_0$ | initial-state distribution |
| $b_t(s)$ | belief $p(s_t \mid o_{1:t}, a_{0:t-1})$ |
| $\pi_\theta(a \mid \cdot)$ | policy with parameters $\theta$ |
| $\xi = (s_0, a_0, s_1, \dots)$ | trajectory |
| $G_t$, $J(\pi)$ | return; expected return |
| $V^\pi$, $Q^\pi$, $A^\pi$ | state value, action value, advantage |
| $\mathcal{D}$ | dataset of demonstrations or transitions |
| $z_t$, $h_t$ | stochastic latent state; deterministic recurrent state (RSSM) |
| $q_\phi$, $p_\theta$ | inference (encoder) model; generative model |
| $\mathbf{x}_t$, $\mathbf{P}_t$ | estimator state and covariance |
| $\mathbf{F}, \mathbf{B}, \mathbf{H}$ | state-transition, control-input and observation matrices |
| $\mathbf{Q}, \mathbf{R}$ | process and measurement noise covariances |
| $\mathbf{K}_t$ | Kalman gain |
| $\mathbf{K}_c$ | camera intrinsic matrix |
| $\mathbf{u}_t$ | control input in classical control (same role as $a_t$) |
| ${}^{A}\mathbf{T}_{B} \in SE(3)$ | rigid transform from frame $B$ to frame $A$ ($\mathbf{R} \in SO(3)$, $\mathbf{p} \in \mathbb{R}^3$) |
| $\mathbf{q}$, $\dot{\mathbf{q}}$; $\mathbf{J}(\mathbf{q})$ | joint positions and velocities; manipulator Jacobian |
| $H$; $N$ | action-chunk length; MPC / prediction horizon |
| $\mathbf{A}_t = a_{t:t+H-1}$ | action chunk |
| $\tau \in [0,1]$; $k$, $K$ | flow-matching time; diffusion step and number of steps |
| $v_\theta(\cdot, \tau)$; $\epsilon_\theta$ | learned velocity field; noise-prediction network |
| $\psi(\mathbf{x})$ | control barrier function, safe set $\{\psi \ge 0\}$ |
| $\mu \sim \Xi$ | simulator parameters drawn from a randomization distribution |
| $\mathbb{E}$, $\mathrm{KL}(\cdot \Vert \cdot)$, $\mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ | expectation, Kullback–Leibler divergence, Gaussian |

Resolved clashes: Kalman gain $\mathbf{K}_t$ vs camera intrinsics $\mathbf{K}_c$; flow time $\tau$ vs trajectory $\xi$; barrier function $\psi$ vs RSSM state $h_t$; chunk length $H$ vs horizon $N$.

# Introduction {#sec:intro}

## The problem {#sec:problem}

For most people, AI has so far meant a text box: you type something and get something back. Such systems read, write and answer questions, but they do nothing in the world we live in. *Physical AI* is the name for what happens when this changes: AI leaves the chat window and enters the physical world, where it must capture the environment through sensors, understand what is happening, predict what will happen next and act on it.

The most common mistake is to associate the topic only with robots. A robot is one delivery mechanism for AI in the physical world, not the only one and often not the most important. An operating room that follows a procedure, a store without checkout lines and a warehouse that reorganizes itself are Physical AI without any visible robot. This document therefore gives particular attention to **smart environments**: spaces in which the "body" of the system is the building, the line or the ward (Chapter [-@sec:smart]).

::: {.callout-note}
**Central hypothesis (course).** The value of a Physical AI system lies in the quality of its perception and prediction, not in how spectacular its body is. The body, when there is one, is the interface with the world and also a data-collection strategy.
:::

## An uneven and quiet adoption {#sec:adoption}

A sentence usually attributed to William Gibson, "the future is already here, it's just not evenly distributed", describes the situation; the attribution is plausible but the exact wording has no confirmed original print source [@qi_gibson]. Driverless cars operate in some cities and not in others; hospitals and warehouses already run systems that perceive and coordinate; but there will be no single launch that marks the technology's arrival. ChatGPT is estimated to have reached about 100 million monthly active users roughly two months after launch, an analyst estimate (UBS, based on Similarweb data) reported by Reuters [@reuters2023chatgpt]; the course argues that Physical AI will instead arrive gradually, sector by sector. For a practitioner the useful question is therefore not "when will it arrive?" but "where is it already appearing?".

## Questions this study answers {#sec:questions}

1. What is Physical AI, and how does it differ from classical robotics and embodied AI? (Chapter [-@sec:foundations])
2. Why now? What changed technically? ([@sec:whynow])
3. How do perception, prediction, decision and action work, formally and in code? (Chapters [-@sec:perception]–[-@sec:control])
4. How is such a system trained and tested without putting people and equipment at risk? (Chapter [-@sec:sim])
5. How are smart environments architected? (Chapter [-@sec:smart])
6. Where does it go wrong, and what governance and regulation apply? (Chapter [-@sec:safety])
7. How should results be read critically? (Chapter [-@sec:eval])
8. How can a developer specialize, and where should each topic be studied in depth? (Chapter [-@sec:path])

## Scope, sources and contribution statement {#sec:contribution}

**This document is a tutorial survey written for study.** It makes no claim of novelty and reports no original experiments. Its value lies in synthesis, depth, correctness and pedagogy. Concretely, it contributes:

- a single notation that connects estimation, control, reinforcement learning, world models and VLAs;
- step-by-step derivations of the core results (Bellman equation, Bayes and Kalman filters, policy gradient, ELBO for latent dynamics models, diffusion and flow-matching objectives, domain randomization as robust optimization);
- a layered reference architecture for smart environments and two *hypothetical* design exercises (an operating-room logistics system and a warehouse digital twin), explicitly labelled as such;
- a critical treatment of evidence: established results, empirical findings, vendor and course claims, and open questions are distinguished throughout.

The starting point was a 25-page study in Brazilian Portuguese based on the *TQ Physical AI* course and eight references. All of its ideas, tables and case studies are preserved here, translated and deepened; statements whose only source is the course are labelled "(course)". The reference list was verified against arXiv, Crossref and official sources in November 2026; numerical claims were re-checked against the primary sources in Stage 5, and the outcome is recorded in `verification_log.md`. Code listings marked "tested" were executed; all others are illustrative sketches.

## How to read this document {#sec:howto}

Chapters [-@sec:foundations] to [-@sec:sim] build the technical stack bottom-up. Chapter [-@sec:smart], the deepest, assembles it into smart environments. Chapters [-@sec:safety] to [-@sec:limits] cover safety, evaluation, cases and open problems; Chapter [-@sec:path] is a study plan with labs. Each chapter opens with learning objectives and closes with key takeaways, common pitfalls, review questions with short answers and suggested readings. Three kinds of boxes appear sparingly: *Practical note for developers*, *Common pitfall* and *Open question*. Readers who only need the smart-environment view can read Chapter [-@sec:foundations], [@sec:fusion], Chapter [-@sec:smart] and Chapter [-@sec:safety].

The page layout is A4. Citations follow the IEEE numeric style.
