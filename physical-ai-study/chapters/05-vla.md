# Vision-Language-Action Models {#sec:vla}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) trace the lineage from language-model planners (SayCan, PaLM-E) to vision-language-action models (RT-2, OpenVLA, π0 and successors); (2) compare action representations: binning, FAST tokens, continuous regression, action chunking, diffusion and flow matching, including their math; (3) describe hierarchical "System 2 / System 1" architectures; (4) reason about training data sources and scaling bottlenecks; (5) adapt a VLA efficiently with LoRA and quantization and budget its latency against the control frequency.
:::

## From language planners to VLAs {#sec:vla-lineage}

The course describes a VLA as a model that takes what the robot *sees* (vision) and what it is *told* (language) and outputs what it should *do* (action) in one network. The lineage, verified against the primary sources, is:

1. **Language models as planners.** **SayCan** combined a large language model's estimate of which skill is *useful* for an instruction with learned value functions estimating which skill is *feasible* in the current state, and selected the skill that maximizes the product [@ahn2022saycan]. The language model never output motor commands.
2. **Embodied multimodal language models.** **PaLM-E** injected continuous sensor embeddings (images, states) into a language model's token stream, producing plans for robots; its largest version has 562B parameters [@driess2023palme].
3. **Robot transformers.** **RT-1** tokenized images and instructions and output discretized actions with a transformer trained on a large real-robot dataset (about 130k episodes over 700+ tasks, collected with 13 robots over 17 months; the model has 35M parameters and runs at 3 Hz) [@brohan2023rt1].
4. **Vision-language-action models.** **RT-2** co-fine-tuned large vision-language models on web data and robot trajectories, representing actions *as text tokens*, and reported emergent semantic generalization over roughly 6k evaluation trials [@brohan2023rt2]. This is the paper that named the category.
5. **Open, generalist policies.** **Octo** is an open transformer diffusion policy trained on 800k trajectories from Open X-Embodiment, designed to be fine-tuned to new sensors and action spaces [@octo2024]. **OpenVLA** is an open 7B-parameter VLA built on Llama 2 with a fused DINOv2+SigLIP vision encoder, trained on 970k trajectories; it outperformed the 55B RT-2-X by 16.5% absolute success rate across 29 tasks and multiple embodiments, with 7x fewer parameters [@kim2024openvla].
6. **Continuous action experts.** **π0** attaches a flow-matching "action expert" to a pre-trained vision-language model to produce high-frequency continuous action chunks, and is trained on a mixture of multiple robot embodiments [@black2024pi0]. **π0.5** adds co-training on heterogeneous data (web, multi-robot, high-level semantic subtasks) to generalize to new homes [@pi2025pi05].
7. **Industrial foundation models.** **Gemini Robotics** builds on Gemini 2.0 and adds a VLA model and an embodied-reasoning model (Gemini Robotics-ER) [@gemini2025robotics]. **GR00T N1** is an open humanoid foundation model with a dual system: a vision-language module ("System 2") for interpretation and a diffusion-transformer module ("System 1") for real-time motor actions [@nvidia2025gr00t].

[@fig:vla] contrasts the two dominant architectural families.

![VLA architecture variants. (a) Token-based: actions are discretized into tokens and decoded autoregressively by the language model. (b) Action-expert: a VLM produces context and a diffusion or flow-matching head produces continuous action chunks. Source: author, after [@brohan2023rt2; @kim2024openvla; @black2024pi0].](../figures/out/fig5_1_vla.png){#fig:vla width=100%}

## Action representations {#sec:actions}

Let $a_t \in \mathbb{R}^{d}$ be an action, e.g., $d = 7$ for end-effector translation (3), rotation (3) and gripper (1). An **action chunk** is $\mathbf{A}_t = (a_t, \dots, a_{t+H-1})$.

### Discretization (binning)

Each dimension is clipped to a range $[l_j, u_j]$ and split into $N$ uniform bins; the bin index becomes a token, and training uses the language model's cross-entropy loss. RT-2 and OpenVLA use $N = 256$ bins per dimension [@brohan2023rt2; @kim2024openvla]. With uniform bins the quantization error per dimension is at most $(u_j - l_j)/(2N)$. Binning reuses the language model unchanged, but autoregressive decoding of $d$ tokens per step limits control frequency, and the per-step bins correlate poorly at high frequency.

### Compressed action tokens: FAST

**FAST** tokenizes an entire chunk: it applies the discrete cosine transform (DCT) per action dimension, quantizes the coefficients, and compresses the result with byte-pair encoding. Smooth high-frequency trajectories become few tokens. FAST+ was trained on 1M trajectories; combined with π0 it scaled to 10k hours of robot data and matched diffusion-based VLAs while reducing training time by up to 5x [@pertsch2025fast].

### Continuous regression and action chunking

A head regresses actions directly, e.g., with an L1 loss. **ACT (Action Chunking with Transformers)** predicts chunks with a conditional VAE and executes them with temporal ensembling; it learned six real-world fine-manipulation tasks at 80–90% success from 10 minutes of demonstrations [@zhao2023act]. Chunking reduces the effective decision horizon and the compounding of errors (Chapter [-@sec:learning]). **OpenVLA-OFT** shows that, for fine-tuning OpenVLA, parallel decoding, action chunking, continuous actions and an L1 objective raise the average LIBERO success from 76.5% to 97.1% while increasing generation throughput [@kim2025oft] ([@fig:libero]).

### Diffusion policies

Plain regression averages over modes: if half of demonstrations go left around an obstacle and half go right, the mean goes straight into it. Generative heads represent multimodal action distributions. **Denoising diffusion** [@ho2020ddpm] defines a forward process that adds Gaussian noise over $K$ steps with schedule $\beta_k$; with $\alpha_k = 1 - \beta_k$ and $\bar\alpha_k = \prod_{i \le k}\alpha_i$, the marginal is closed-form:

$$q(\mathbf{A}^k \mid \mathbf{A}^0) = \mathcal{N}\big(\sqrt{\bar\alpha_k}\,\mathbf{A}^0,\ (1-\bar\alpha_k)\mathbf{I}\big) \iff \mathbf{A}^k = \sqrt{\bar\alpha_k}\,\mathbf{A}^0 + \sqrt{1-\bar\alpha_k}\,\boldsymbol\epsilon,\ \boldsymbol\epsilon \sim \mathcal{N}(\mathbf{0}, \mathbf{I}).$$ {#eq:ddpm-forward}

(The closed form follows by induction: the sum of independent Gaussian noises with variances $\alpha_k(1-\bar\alpha_{k-1})$ and $1-\alpha_k$ has variance $1 - \bar\alpha_k$.) A network $\boldsymbol\epsilon_\theta$ is trained to predict the noise, conditioned on the observation $o$:

$$\mathcal{L}_{\text{DDPM}}(\theta) = \mathbb{E}_{k, \mathbf{A}^0, \boldsymbol\epsilon}\Big[\big\| \boldsymbol\epsilon - \boldsymbol\epsilon_\theta\big(\sqrt{\bar\alpha_k}\mathbf{A}^0 + \sqrt{1-\bar\alpha_k}\boldsymbol\epsilon,\ k,\ o\big)\big\|^2\Big].$$ {#eq:ddpm-loss}

Ho et al. showed that this simplified objective corresponds to a reweighted variational bound [@ho2020ddpm]. Sampling starts from noise and iteratively denoises. **Diffusion Policy** applied this to visuomotor control with action chunks and receding-horizon execution, improving average success by 46.9% over prior methods across 12 tasks from 4 benchmarks [@chi2023diffusionpolicy].

### Flow matching

Flow matching learns a velocity field $v_\theta$ whose ordinary differential equation transports noise to data [@lipman2023flow]. With the linear (rectified-flow) interpolation path [@liu2023rectified], for $\tau \in [0, 1]$:

$$\mathbf{A}^\tau = (1-\tau)\,\boldsymbol\epsilon + \tau\,\mathbf{A}, \qquad \frac{d\mathbf{A}^\tau}{d\tau} = \mathbf{A} - \boldsymbol\epsilon,$$ {#eq:fm-path}

and the **conditional flow-matching** loss regresses the network onto this target velocity:

$$\mathcal{L}_{\text{CFM}}(\theta) = \mathbb{E}_{\tau, \mathbf{A}, \boldsymbol\epsilon}\big[\| v_\theta(\mathbf{A}^\tau, \tau, o) - (\mathbf{A} - \boldsymbol\epsilon)\|^2\big].$$ {#eq:cfm}

Lipman et al. showed that the gradient of this conditional objective equals that of regressing the (intractable) marginal velocity field, so minimizing [@eq:cfm] learns the correct transport [@lipman2023flow]. At inference, integrate $\mathbf{A}^{\tau+\delta} = \mathbf{A}^\tau + \delta\, v_\theta(\mathbf{A}^\tau, \tau, o)$ from $\tau = 0$ to 1 with a few Euler steps (π0 uses 10 integration steps, i.e. $\delta = 0.1$ [@black2024pi0]). Papers differ in whether $\tau = 0$ denotes noise or data; check the convention before reusing code. π0 uses flow matching for its action expert [@black2024pi0].

```{#lst:fm .python caption="Flow-matching training step and Euler sampler for an action head (illustrative, not tested)."}
def fm_loss(v_net, obs_emb, actions):            # actions: [B, H, d]
    eps = torch.randn_like(actions)
    tau = torch.rand(actions.shape[0], 1, 1)
    a_tau = (1 - tau) * eps + tau * actions      # Eq. (5.3)
    return ((v_net(a_tau, tau, obs_emb) - (actions - eps))**2).mean()  # Eq. (5.4)

@torch.no_grad()
def sample(v_net, obs_emb, shape, steps=10):
    a = torch.randn(shape)
    for i in range(steps):
        tau = torch.full((shape[0], 1, 1), i / steps)
        a = a + (1 / steps) * v_net(a, tau, obs_emb)
    return a                                     # one action chunk
```

## Architectures {#sec:vla-arch}

A typical VLA has (i) a **vision encoder** (ViT-based, often SigLIP and/or DINOv2 features [@zhai2023siglip; @oquab2023dinov2]); (ii) a **projector** mapping visual features to the language model's embedding space; (iii) a **language-model backbone**; and (iv) an **action head** (token decoder or diffusion/flow expert). Proprioception (joint states) is added as extra tokens or features.

**Cross-embodiment training.** Robots differ in kinematics, cameras and action spaces. Open X-Embodiment pooled data from 22 robots across 21 institutions, covering 527 skills, and showed positive transfer from training RT-X models on the mixture [@oxe2023]. Practical techniques are normalized action spaces, per-embodiment heads or tokens, and padding to a maximum action dimension.

**Hierarchical "System 2 / System 1".** Reasoning about an instruction at 1–10 Hz and controlling motors at 50–200 Hz are different problems. Hierarchical designs pair a slow vision-language planner with a fast visuomotor policy: GR00T N1 makes this split explicit [@nvidia2025gr00t], and Gemini Robotics-ER is positioned as the embodied reasoning layer above action models [@gemini2025robotics]. The terms "System 1/2" borrow loosely from psychology and should be read as "fast reactive / slow deliberative".

## Training data {#sec:vla-data}

The course stresses that physical data is the bottleneck: unlike text, it cannot be scraped. Sources are:

- **Teleoperation** on real robots: highest quality, most expensive. DROID collected 76k trajectories (350 hours) in 564 scenes and 84 tasks with 50 collectors over 12 months [@khazatsky2024droid]; BridgeData V2 provides 60,096 trajectories across 24 environments on a low-cost robot [@walke2023bridgev2].
- **Aggregated multi-robot datasets**: Open X-Embodiment [@oxe2023].
- **Egocentric human video**: Ego4D has 3,670 hours from 931 camera wearers in 74 locations across 9 countries [@grauman2022ego4d]; EPIC-KITCHENS-100 covers kitchen activities [@damen2022epic100]. Human video lacks robot actions, so it is used for representations, latent actions or world models.
- **Simulation and synthetic data** (Chapter [-@sec:sim]), and world-model-generated data [@nvidia2025cosmos].

The original document's point about "the body as data strategy" remains valid: each robot embodiment and sensor layout produces data that only it can produce, and organizations that instrument their operations accumulate a dataset others cannot buy. [@fig:datasets] compares the scale of the datasets used by recent open models.

![Scale of real-robot training data reported by recent open models and datasets (trajectories). Source: [@khazatsky2024droid; @octo2024; @kim2024openvla].](../figures/out/fig5_2_datasets.png){#fig:datasets width=80%}

## Efficient adaptation and deployment {#sec:vla-adapt}

**LoRA** freezes pre-trained weights $\mathbf{W}_0 \in \mathbb{R}^{d \times k}$ and learns a low-rank update $\Delta\mathbf{W} = \mathbf{B}\mathbf{A}$ with $\mathbf{B} \in \mathbb{R}^{d \times r}$, $\mathbf{A} \in \mathbb{R}^{r \times k}$, $r \ll \min(d, k)$; trainable parameters drop from $dk$ to $r(d + k)$. For GPT-3 175B, LoRA reduced trainable parameters by 10,000x and GPU memory by 3x [@hu2022lora]. **QLoRA** fine-tunes on top of a 4-bit quantized base model [@dettmers2023qlora]. OpenVLA reports LoRA fine-tuning and quantized inference as practical adaptation paths [@kim2024openvla]. Distillation into smaller student policies is a further option.

**Latency budget.** If the controller needs a new action every $1/f_c$ seconds and inference takes $t_{\text{inf}}$, then per-step inference requires $t_{\text{inf}} < 1/f_c$. With chunks of length $H$ executed open-loop, the requirement relaxes to $t_{\text{inf}} < H/f_c$ at the cost of reacting later to surprises. Example: a 7B token-based VLA running at 5 Hz cannot directly drive a 50 Hz controller; a chunk of $H = 10$ actions or a fast low-level policy is needed. Chapter [-@sec:control] places this in a full end-to-end budget.

## Comparison of representative models {#sec:vla-table}

Table: Representative language-conditioned robot models. Parameters and data as reported by the primary source; "—" means not reported in the cited source. {#tbl:vla}

| Model (year) | Params | Backbone / encoders | Action head | Training data | Reported evidence | Source |
|---|---|---|---|---|---|---|
| SayCan (2022) | — (uses PaLM) | LLM + value functions | Skill selection | Real kitchen skills | Long-horizon instructions on a mobile manipulator | [@ahn2022saycan] |
| PaLM-E (2023) | up to 562B | PaLM + ViT | Text plans | Web + robot + VQA | Embodied reasoning, planning | [@driess2023palme] |
| RT-1 (2022) | 35M | EfficientNet + transformer | 256-bin tokens | ~130k real episodes, 700+ tasks | Real-world generalization | [@brohan2023rt1] |
| RT-2 (2023) | 55B (PaLI-X); 12B (PaLM-E) | VLM | Text tokens (256 bins) | Web + RT-1 data | ~6k evaluation trials | [@brohan2023rt2] |
| Octo (2024) | 27M / 93M | Transformer | Diffusion | 800k OXE trajectories | 9 robot platforms | [@octo2024] |
| OpenVLA (2024) | 7B | Llama 2 + DINOv2 + SigLIP | 256-bin tokens | 970k trajectories | +16.5% vs RT-2-X over 29 tasks | [@kim2024openvla] |
| OpenVLA-OFT (2025) | 7B | as OpenVLA | Parallel continuous chunks, L1 | Fine-tuning | LIBERO 76.5% → 97.1% | [@kim2025oft] |
| π0 (2024) | 3.3B (3B VLM + 300M expert) | PaliGemma + action expert | Flow matching | Multi-embodiment mix + OXE | Dexterous tasks (laundry folding) | [@black2024pi0] |
| π0 + FAST (2025) | as π0 | as π0 | DCT+BPE tokens | 10k hours | Matches diffusion VLA, ≤5x faster training | [@pertsch2025fast] |
| Gemini Robotics (2025) | — | Gemini 2.0 | — | — | Vendor-reported generality | [@gemini2025robotics] |
| GR00T N1 (2025) | 2.2B (1.34B VLM) | VLM + diffusion transformer | Diffusion (flow) | Real, human video, synthetic | Humanoid tasks | [@nvidia2025gr00t] |

![LIBERO average success rate reported for OpenVLA and OpenVLA-OFT (four suites). Published numbers only. Source: [@kim2025oft].](../figures/out/fig5_3_libero.png){#fig:libero width=70%}

::: {.callout-warning}
**Common pitfall.** Comparing success rates across papers that use different robots, tasks, numbers of trials or evaluation protocols. Numbers in [@tbl:vla] are not on a common scale; Chapter [-@sec:eval] explains how to read them.
:::

## Key takeaways {.unnumbered}

- VLAs unify perception, language grounding and action; lineage runs from SayCan and PaLM-E to RT-2, OpenVLA, π0 and dual-system models.
- Action representation matters as much as the backbone: binning is simple, FAST compresses, chunking reduces compounding errors, diffusion and flow matching model multimodality.
- Data is the bottleneck; teleoperation, cross-embodiment pooling, human video and simulation are complementary.
- Latency must be budgeted against control frequency; chunking and hierarchy are the main tools.

## Common pitfalls {.unnumbered}

- Treating a 5 Hz VLA as a low-level controller.
- Regressing actions with L2 on multimodal demonstrations.
- Mixing flow-matching time conventions between papers and code.
- Reading vendor announcements as benchmark evidence.

## Review questions {.unnumbered}

1. *What does SayCan multiply, and why?* LLM usefulness and value-function feasibility, so plans are both relevant and executable.
2. *Maximum quantization error with 256 bins over $[-1, 1]$?* $2/512 \approx 0.0039$.
3. *Why do diffusion and flow heads help with multimodal demonstrations?* They model the full distribution instead of its mean.
4. *Write the CFM target velocity for the linear path.* $\mathbf{A} - \boldsymbol\epsilon$ ([@eq:cfm]).
5. *How many trainable parameters does LoRA add to a $4096 \times 4096$ matrix with $r = 16$?* $16 \cdot 8192 = 131{,}072$.
6. *Inference takes 150 ms and control runs at 50 Hz; what chunk length is needed?* $H \ge 0.15 \cdot 50 = 7.5$, so at least 8.
7. *Why is egocentric human video useful despite lacking robot actions?* Representations, affordances and world models.

## Suggested readings {.unnumbered}

RT-2 [@brohan2023rt2]; OpenVLA and its code [@kim2024openvla]; π0 [@black2024pi0]; Diffusion Policy [@chi2023diffusionpolicy]; flow matching [@lipman2023flow]; Open X-Embodiment [@oxe2023]; OpenVLA-OFT [@kim2025oft].
