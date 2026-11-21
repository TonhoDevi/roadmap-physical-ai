# Learning Path and Practical Labs {#sec:path}

::: {.objectives}
**Learning objectives.** After this chapter you should have: (1) a staged study plan with prerequisites and time estimates; (2) six reproducible labs with goals, setup, steps, expected outputs and pitfalls; (3) a list of signals to follow adoption in your sector.
:::

## Study plan {#sec:plan}

The sequence assumes a software developer with strong technical skills. It goes from what is usually most accessible to what requires hardware or partnerships. Hour estimates are the author's rough guidance for focused study, not measured values.

Table: Suggested study path (original six stages extended with hours and chapter pointers). {#tbl:path}

| Stage | Goal | Topics | Where to go deeper | Est. hours | Chapters |
|---|---|---|---|---|---|
| 1. Foundations | Consolidate AI and robotics basics | Deep learning, RL, computer vision; kinematics, control and embedded systems; ROS 2 | [@sutton2018rl; @lynch2017modern; @macenski2022ros2] | 80–120 | 2, 6, 7 |
| 2. Perception | Understand how the system "sees" | Sensors, calibration, fusion, mapping and localization | [@thrun2005probabilistic; @hartley2004mvg; @cadena2016slam] | 50–80 | 3 |
| 3. World models | Understand prediction and latent learning | Recurrent and generative world models, training "in a dream", world foundation models | [@ha2018worldmodels; @hafner2023dreamerv3; @nvidia2025cosmos] | 30–50 | 4 |
| 4. VLAs and data | Build and adapt generalist policies | Action tokenization, LoRA, quantization, multi-robot data formats, evaluation | [@brohan2023rt2; @kim2024openvla; @black2024pi0; @oxe2023] | 50–80 | 5, 11 |
| 5. Simulation | Train and validate safely | Physics simulators, digital twins, domain randomization, sim-to-real evaluation | [@tobin2017dr; @nvidia_isaaclab; @todorov2012mujoco] | 40–60 | 8 |
| 6. Safety and governance | Operate responsibly | Guardrails, escalation, rollback, IT/OT security, risk management, standards | [@nist2023airmf; @leveson2011safer; @iec62443] | 30–40 | 10 |
| 7. Smart environments (new) | Design spaces that close the loop | Event streaming, twins, orchestration, standards, privacy | [@kreps2011kafka; @vda5050; @dwork2014dp] | 40–60 | 9 |

## Labs {#sec:labs}

::: {.callout-note}
**Status of the labs.** The labs are designs for the reader to execute. The author has not run Labs 1–6 for this edition, and no results are claimed. Only the small scripts in `code/` (Bayes filter, Kalman example, task allocation, Wilson interval) were executed.
:::

**Lab 1: Fine-tune OpenVLA with LoRA.** *Goal*: adapt an open VLA to a small task suite and observe the effect of action representation on latency. *Setup*: GPU with sufficient memory for LoRA on a 7B model (check the repository's current requirements), the OpenVLA repository [@kim2024openvla], a LIBERO suite [@liu2023libero]. *Steps*: (1) run the provided evaluation of the base checkpoint; (2) fine-tune with LoRA on one suite; (3) evaluate with ≥ 50 episodes per task and Wilson intervals; (4) measure inference latency per action; (5) optionally compare with the OFT recipe [@kim2025oft]. *Expected outputs*: success table with intervals, latency histogram. *Pitfalls*: action normalization statistics not matching the dataset; evaluating on training seeds.

**Lab 2: Explore multi-robot data.** *Goal*: understand how embodiments represent observations and actions. *Setup*: a few Open X-Embodiment datasets in RLDS format [@oxe2023]. *Steps*: load two datasets, plot action distributions per dimension, compare frames, control rates and gripper conventions. *Expected output*: a short report of conventions and a normalization function. *Pitfalls*: mixing delta and absolute actions; rotation representations.

**Lab 3: Implement a small world model ("learning in a dream").** *Goal*: reproduce the V–M–C idea [@ha2018worldmodels] in a simple environment (e.g., CarRacing or a grid world). *Steps*: (1) collect random rollouts; (2) train a VAE; (3) train an RNN to predict next latents; (4) train a small controller in the learned model; (5) evaluate in the real environment. *Expected output*: return in dream vs reality; examples of model exploitation ([@sec:dreamer]). *Pitfalls*: overfitting the RNN to random-policy data; too-long dreams.

**Lab 4: Domain randomization for a synthetic detector.** *Goal*: measure the sim-to-real drop and how randomization reduces it [@tobin2017dr]. *Steps*: (1) render synthetic images of 2–3 objects with random textures, lighting and camera poses; (2) train a detector with and without randomization; (3) label ~100 real photos; (4) compare mAP with intervals over seeds. *Pitfalls*: real test images leaking into training; too few real images for a meaningful comparison.

**Lab 5: Mini digital twin with a streaming pipeline.** *Goal*: build Exercise B ([@sec:ex-wh]) in miniature. *Setup*: MQTT broker, a Kafka-compatible log, a simulated fleet publishing positions, a stream processor and a 2-D map. *Steps*: (1) define the data contract ([@lst:contract]); (2) publish simulated AMR and person positions with event timestamps and injected delays; (3) compute zone occupancy in event time with staleness handling ([@lst:wh]); (4) implement the mode decision of [@lst:modes]; (5) inject a network partition and verify that stale zones are treated as occupied. *Pitfalls*: processing-time windows; no timeouts.

**Lab 6: Map your own domain.** List the three messiest hand-offs in your organization and describe, in terms of the sense–predict–act loop, what a system would need to perceive and predict. Then fill in the eight layers of [@fig:architecture] for one of them and choose two or three KPIs.

## Signals to follow adoption {#sec:signals}

- Specialized press in your sector, not only general AI news: the signal is in the vertical (insurance, health, logistics, etc.).
- Tasks that used to require physical presence and no longer do; spaces quietly being equipped with more sensors.
- Hands-on experience: use an AI video generator while watching the physics it reproduces; ride an autonomous-car service if one exists in your city; try AI agents that operate software for you (clicking in a browser and executing tasks), which are the bridge between text and action with consequences.

The course's guiding question remains the best one for specialization: *where is this already showing up?*

## Further reading and resources {.unnumbered}

From the original document: the RT-2 project site (actions as text tokens, demonstrations), the OpenVLA repository (code, fine-tuning and evaluation), the Open X-Embodiment site (datasets and models), the NVIDIA Cosmos technical reports (evolution of the platform), and the NIST AI RMF Core and AI RMF pages (functions, revision status) [@brohan2023rt2; @kim2024openvla; @oxe2023; @nvidia2025cosmos; @nist2023airmf].
