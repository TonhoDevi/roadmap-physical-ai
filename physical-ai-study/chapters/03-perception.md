# Perception, State Estimation and Sensor Fusion {#sec:perception}

::: {.objectives}
**Learning objectives.** After this chapter you should be able to: (1) choose sensor modalities for a robot or a smart space and state their failure modes; (2) project a 3-D point into an image with the pinhole model and explain calibration and time synchronization; (3) derive and run the Kalman filter, and explain when the EKF, UKF or a particle filter is needed; (4) compare early, mid and late fusion, including bird's-eye-view representations and multi-camera tracking; (5) explain SLAM as a pose-graph problem; (6) use vision foundation models and 3-D representations sensibly, with calibrated uncertainty.
:::

## "Sensors first, motors last" {#sec:sensors-first}

People who see an autonomous car for the first time are impressed by the steering wheel turning on its own. Turning a wheel and pressing a pedal is the easy part; we have known how to do it for a long time. It is the output side. The hard part is the input. From the car's point of view the data stream is like drinking from a fire hose: light from cameras, distances reflected from objects, speed, position and motion, millions of points per second from different sensors at once. From this the system must build a reliable picture of the world: this is a person, that is a cyclist, the object crossing the lane is a rock that requires braking or a plastic bag that can be driven over. The course calls the resulting rule of thumb **"sensors first, motors last"**: when assessing where the difficulty and the value lie in any Physical AI system, look at the input side.

A current robot vacuum is much better than one from five or ten years ago, yet its wheels, brushes and suction are essentially the same. The difference lies in perceiving the room: where the walls are, whether the object on the floor is a cable, where the edge of a staircase is (course example). The same principle scales to whole spaces: an operating room lined with sensors, or a store that knows what you took from the shelf, is a grid of sensors fused into a live understanding of everything that happens between its walls.

## Sensor modalities {#sec:modalities}

[@tbl:sensors] summarizes the modalities used in robots and smart environments. The right column is the one to read first: every modality fails, and robust systems combine modalities whose failure modes are uncorrelated.

Table: Sensor modalities and their typical failure modes (general engineering knowledge; see [@thrun2005probabilistic] for probabilistic models of several of them). {#tbl:sensors}

| Modality | Measures | Strengths | Typical failure modes |
|---|---|---|---|
| RGB camera | Light intensity per pixel | Cheap, dense, semantic | Low light, glare, motion blur, no direct depth |
| Depth (stereo, structured light, ToF) | Per-pixel range | Dense 3-D at short range | Shiny/transparent surfaces, sunlight interference |
| LiDAR | Range by time of flight | Accurate geometry, illumination-independent | Rain/fog/dust, sparse at distance, cost |
| Radar / mmWave | Range, radial velocity | Weather-robust, sees velocity directly; privacy-friendly indoors | Low angular resolution, multipath |
| IMU | Angular rate, specific force | High rate, no external dependency | Drift (bias), needs integration |
| Wheel/joint encoders | Joint angles, wheel rotation | Precise, high rate | Slip, backlash |
| Force/torque, tactile | Contact forces, pressure maps | Essential for contact-rich manipulation | Noise, calibration drift, wear |
| Microphones | Sound | Events (alarms, speech), cheap | Noise, privacy |
| RFID / UWB | Tag identity; UWB range | Identity and indoor position of assets | Occlusion by metal or water, infrastructure needed |
| Thermal | Infrared radiance | Works in darkness; privacy-preserving occupancy | Low resolution, cost |
| IoT / PLC signals | Door contacts, machine states, energy | Ground truth of process state | Heterogeneous protocols, clock skew |

In smart environments the dominant configuration is a **multi-camera network** plus building and machine signals. The camera network raises problems that single robots do not have: coverage planning, cross-camera identity, bandwidth and, above all, privacy (Chapters [-@sec:smart] and [-@sec:safety]).

## Geometry, calibration and time {#sec:geometry}

### The pinhole camera model

A point $\mathbf{X}_w$ in world coordinates is first expressed in the camera frame by the extrinsic transform ${}^{c}\mathbf{T}_{w} = (\mathbf{R}, \mathbf{p})$: $\mathbf{X}_c = \mathbf{R}\mathbf{X}_w + \mathbf{p} = (X, Y, Z)^\top$. The pinhole model then projects it to pixel coordinates $(u, v)$ [@hartley2004mvg]:

$$\lambda \begin{pmatrix} u \\ v \\ 1 \end{pmatrix} = \mathbf{K}_c \begin{pmatrix} X \\ Y \\ Z \end{pmatrix}, \qquad \mathbf{K}_c = \begin{pmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{pmatrix},$$ {#eq:pinhole}

with $\lambda = Z$ the depth, $f_x, f_y$ the focal lengths in pixels, $(c_x, c_y)$ the principal point and $s$ the skew (usually 0). Dividing by $Z$: $u = f_x X/Z + c_x$, $v = f_y Y/Z + c_y$. Depth is lost in the division, which is why a single camera cannot measure metric distance without extra assumptions.

Real lenses add **distortion**. The common radial model maps normalized coordinates $(x, y) = (X/Z, Y/Z)$ with $r^2 = x^2 + y^2$ to $x_d = x(1 + k_1 r^2 + k_2 r^4 + k_3 r^6)$ (similarly for $y$), plus tangential terms [@hartley2004mvg].

**Numeric example.** With $f_x = f_y = 600$, $c_x = 320$, $c_y = 240$, a point at $(0.5, -0.2, 2.0)$ m in the camera frame projects to $u = 600 \cdot 0.25 + 320 = 470$, $v = 600 \cdot (-0.1) + 240 = 180$.

### Calibration and extrinsics

**Intrinsic calibration** estimates $\mathbf{K}_c$ and the distortion coefficients, typically from several views of a planar checkerboard with Zhang's method: each view gives a homography from which linear constraints on $\mathbf{K}_c$ follow, refined by nonlinear least squares on reprojection error [@zhang2000calib]. **Extrinsic calibration** estimates the transforms between sensors (camera–LiDAR, camera–robot base "hand–eye") and, in smart spaces, between every camera and a common site frame. Transforms compose: ${}^{A}\mathbf{T}_{C} = {}^{A}\mathbf{T}_{B}\,{}^{B}\mathbf{T}_{C}$. An error of $0.5^\circ$ in a camera's rotation displaces a point 10 m away by $10 \tan(0.5^\circ) \approx 8.7$ cm, which is enough to merge or split tracks in a warehouse.

### Time synchronization

Fusion assumes that measurements refer to known instants. Three practices matter: hardware triggering or a shared clock (e.g., Precision Time Protocol on the network); timestamping at acquisition, not arrival ([@sec:time]); and interpolating or predicting states to a common time before fusing. At 2 m/s, a 50 ms timestamp error is a 10 cm position error, comparable to the sensor noise of a good LiDAR.

## State estimation {#sec:estimation}

[@sec:formal] introduced the discrete Bayes filter ([@eq:belief]). For continuous states the sums become integrals:

$$\bar b_t(\mathbf{x}) = \int P(\mathbf{x} \mid \mathbf{x}', \mathbf{u}_t)\, b_{t-1}(\mathbf{x}')\, d\mathbf{x}', \qquad b_t(\mathbf{x}) = \eta\, Z(\mathbf{z}_t \mid \mathbf{x})\, \bar b_t(\mathbf{x}).$$ {#eq:bayes-cont}

Here $\mathbf{z}_t$ is the measurement (an observation $o_t$). The integral has a closed form only in special cases; the filters below are the standard ways to compute or approximate it [@thrun2005probabilistic].

### The Kalman filter

**Assumptions.** Linear dynamics and measurements with additive Gaussian noise, and a Gaussian initial belief:

$$\mathbf{x}_t = \mathbf{F}\mathbf{x}_{t-1} + \mathbf{B}\mathbf{u}_t + \mathbf{w}_t,\ \mathbf{w}_t \sim \mathcal{N}(\mathbf{0}, \mathbf{Q}); \qquad \mathbf{z}_t = \mathbf{H}\mathbf{x}_t + \mathbf{v}_t,\ \mathbf{v}_t \sim \mathcal{N}(\mathbf{0}, \mathbf{R}).$$ {#eq:lgssm}

Under these assumptions the belief stays Gaussian, $b_t = \mathcal{N}(\hat{\mathbf{x}}_t, \mathbf{P}_t)$ [@kalman1960].

**Prediction.** A linear map of a Gaussian plus independent Gaussian noise is Gaussian, with mean and covariance

$$\hat{\mathbf{x}}_t^- = \mathbf{F}\hat{\mathbf{x}}_{t-1} + \mathbf{B}\mathbf{u}_t, \qquad \mathbf{P}_t^- = \mathbf{F}\mathbf{P}_{t-1}\mathbf{F}^\top + \mathbf{Q}.$$ {#eq:kf-predict}

The covariance follows from $\mathrm{Cov}(\mathbf{F}\mathbf{x} + \mathbf{w}) = \mathbf{F}\,\mathrm{Cov}(\mathbf{x})\,\mathbf{F}^\top + \mathbf{Q}$ when $\mathbf{x}$ and $\mathbf{w}$ are independent.

**Update (derivation).** Stack state and measurement. Under the predicted belief they are jointly Gaussian:

$$\begin{pmatrix} \mathbf{x} \\ \mathbf{z} \end{pmatrix} \sim \mathcal{N}\left( \begin{pmatrix} \hat{\mathbf{x}}^- \\ \mathbf{H}\hat{\mathbf{x}}^- \end{pmatrix}, \begin{pmatrix} \mathbf{P}^- & \mathbf{P}^-\mathbf{H}^\top \\ \mathbf{H}\mathbf{P}^- & \mathbf{S} \end{pmatrix} \right), \qquad \mathbf{S} = \mathbf{H}\mathbf{P}^-\mathbf{H}^\top + \mathbf{R}.$$

The off-diagonal block is $\mathrm{Cov}(\mathbf{x}, \mathbf{H}\mathbf{x} + \mathbf{v}) = \mathbf{P}^-\mathbf{H}^\top$. For a jointly Gaussian pair, the conditional $p(\mathbf{x} \mid \mathbf{z})$ is Gaussian with mean $\boldsymbol{\mu}_x + \boldsymbol{\Sigma}_{xz}\boldsymbol{\Sigma}_{zz}^{-1}(\mathbf{z} - \boldsymbol{\mu}_z)$ and covariance $\boldsymbol{\Sigma}_{xx} - \boldsymbol{\Sigma}_{xz}\boldsymbol{\Sigma}_{zz}^{-1}\boldsymbol{\Sigma}_{zx}$ (a standard result obtained by completing the square). Substituting the blocks and defining the **Kalman gain** $\mathbf{K}_t = \mathbf{P}_t^-\mathbf{H}^\top\mathbf{S}_t^{-1}$:

$$\hat{\mathbf{x}}_t = \hat{\mathbf{x}}_t^- + \mathbf{K}_t(\mathbf{z}_t - \mathbf{H}\hat{\mathbf{x}}_t^-), \qquad \mathbf{P}_t = (\mathbf{I} - \mathbf{K}_t\mathbf{H})\mathbf{P}_t^-.$$ {#eq:kf-update}

The term $\mathbf{y}_t = \mathbf{z}_t - \mathbf{H}\hat{\mathbf{x}}_t^-$ is the **innovation** and $\mathbf{S}_t$ its covariance. The gain balances trust: with a precise sensor ($\mathbf{R} \to \mathbf{0}$, $\mathbf{H}$ invertible) $\mathbf{K}_t \to \mathbf{H}^{-1}$ and the estimate follows the measurement; with a poor sensor ($\mathbf{R} \to \infty$) $\mathbf{K}_t \to \mathbf{0}$ and the prediction is kept.

**Worked numeric example (1-D tracking of a cart).** State $x = (p, v)^\top$ (position, velocity), $\Delta t = 1$ s, constant-velocity model $\mathbf{F} = \begin{pmatrix}1 & 1\\0 & 1\end{pmatrix}$, no control, $\mathbf{Q} = \mathrm{diag}(0.01, 0.01)$, position measured with $\mathbf{H} = (1\ 0)$ and $R = 0.25$ (σ = 0.5 m). Start from $\hat{x}_0 = (0, 1)^\top$ and $\mathbf{P}_0 = \mathrm{diag}(1, 1)$; the first measurement is $z_1 = 1.3$.

1. Predict: $\hat{x}_1^- = (1, 1)^\top$; $\mathbf{F}\mathbf{P}_0\mathbf{F}^\top = \begin{pmatrix}2&1\\1&1\end{pmatrix}$, so $\mathbf{P}_1^- = \begin{pmatrix}2.01&1\\1&1.01\end{pmatrix}$.
2. Innovation: $y = 1.3 - 1 = 0.3$; $S = 2.01 + 0.25 = 2.26$.
3. Gain: $\mathbf{K} = (2.01, 1)^\top / 2.26 = (0.8894, 0.4425)^\top$.
4. Update: $\hat{x}_1 = (1 + 0.8894 \cdot 0.3,\ 1 + 0.4425 \cdot 0.3) = (1.2668, 1.1327)$; position variance $P_{11} = (1 - 0.8894) \cdot 2.01 = 0.2223$.

The position variance fell from 2.01 to 0.22, below the sensor's own 0.25, because the prediction and the measurement are combined. The velocity was never measured but was corrected through the correlation in $\mathbf{P}_1^-$. [@lst:kf] reproduces these numbers.

```{#lst:kf .python caption="Kalman filter step reproducing the worked example (tested; code/kalman_example.py)."}
import numpy as np

F = np.array([[1., 1.], [0., 1.]]); H = np.array([[1., 0.]])
Q = 0.01 * np.eye(2); R = np.array([[0.25]])
x = np.array([0., 1.]); P = np.eye(2)

def kf_step(x, P, z):
    x, P = F @ x, F @ P @ F.T + Q                 # predict (Eq. 3.4)
    S = H @ P @ H.T + R                           # innovation covariance
    K = P @ H.T @ np.linalg.inv(S)                # Kalman gain
    x = x + K @ (z - H @ x)                       # update (Eq. 3.5)
    P = (np.eye(2) - K @ H) @ P
    return x, P

x, P = kf_step(x, P, np.array([1.3]))
print(np.round(x, 4), round(P[0, 0], 4))         # [1.2668 1.1327] 0.2223
```

### Nonlinear filters: EKF, UKF and particle filters

Most robot models are nonlinear: $\mathbf{x}_t = g(\mathbf{x}_{t-1}, \mathbf{u}_t) + \mathbf{w}_t$, $\mathbf{z}_t = h(\mathbf{x}_t) + \mathbf{v}_t$ (a range-bearing sensor, a camera projection).

- **Extended Kalman filter (EKF).** Linearize with first-order Taylor expansions at the current estimate: $\mathbf{F}_t = \partial g/\partial \mathbf{x}$ at $\hat{\mathbf{x}}_{t-1}$, $\mathbf{H}_t = \partial h/\partial \mathbf{x}$ at $\hat{\mathbf{x}}_t^-$; propagate the mean through $g$ and $h$ and the covariance with the Jacobians [@thrun2005probabilistic]. It fails when the function is strongly nonlinear over the spread of the belief, and Jacobian bugs are a classic source of divergence.
- **Unscented Kalman filter (UKF).** Propagate $2n + 1$ deterministically chosen *sigma points* through the nonlinear functions and recompute mean and covariance from them. This captures the mean and covariance accurately to second order for any nonlinearity, without Jacobians [@julier2004ukf].
- **Particle filter.** Represent the belief by $M$ weighted samples; propagate each through the motion model, weight it by $Z(\mathbf{z}_t \mid \mathbf{x}^{[m]})$, and resample. It handles multimodal beliefs (e.g., global localization in a symmetric building) at a cost that grows quickly with state dimension [@thrun2005probabilistic].

::: {.callout-warning}
**Common pitfall.** Tuning $\mathbf{Q}$ and $\mathbf{R}$ until plots "look smooth". An over-confident filter (too small $\mathbf{Q}$) ignores real manoeuvres and later rejects correct measurements. Check consistency instead: the normalized innovation squared $\mathbf{y}_t^\top\mathbf{S}_t^{-1}\mathbf{y}_t$ should follow a $\chi^2$ distribution with $\dim(\mathbf{z})$ degrees of freedom.
:::

## Sensor fusion {#sec:fusion}

Taking a raw stream from multiple sensors and fusing it into a single, coherent understanding of what is happening now is called **sensor fusion**. [@fig:fusion] shows the generic pipeline.

![Sensor-fusion pipeline: heterogeneous sensors are synchronized and calibrated, fused at the raw, feature or object level, filtered into a state with uncertainty, and published as a world state. Source: author.](../figures/out/fig3_1_fusion.png){#fig:fusion width=100%}

- **Early (low-level) fusion** combines raw data, e.g., projecting LiDAR points into the image to give pixels depth. It keeps the most information but requires precise calibration and synchronization.
- **Mid-level (feature) fusion** combines learned features from each sensor in a shared space. The **bird's-eye-view (BEV)** representation, a top-down grid around the vehicle or across a site, has become a common shared space: BEVFormer builds BEV features from multiple cameras with spatio-temporal attention [@li2022bevformer], and BEVFusion fuses camera and LiDAR features in BEV for multiple tasks [@liu2023bevfusion]. Occupancy grids (each cell holds the probability of being occupied) are the classical equivalent [@thrun2005probabilistic].
- **Late (object-level) fusion** combines detections or tracks from independent pipelines, e.g., with a Kalman filter per object. It is modular and easy to debug but loses information discarded by each pipeline.

**Multi-camera tracking and re-identification.** In smart environments the key output is often *who or what is where over time* across many cameras. Multi-target multi-camera (MTMC) tracking associates detections across time and across views; Ristani et al. defined identity-based measures (IDF1) and a dataset for it [@ristani2016mtmc]. Associating the same person or object between non-overlapping cameras is **re-identification** (re-ID), surveyed by Ye et al. [@ye2021reid]. Single-camera multi-object tracking benchmarks are maintained in MOTChallenge [@dendorfer2021motchallenge]. Re-ID of people is also biometric-adjacent processing with legal consequences (Chapter [-@sec:safety]); asset tracking with RFID/UWB tags avoids most of it.

## SLAM and localization {#sec:slam}

**Localization** estimates the robot's pose in a known map; **simultaneous localization and mapping (SLAM)** estimates both. Modern SLAM is usually formulated as a **pose graph**: nodes are poses $\mathbf{x}_i$ (and possibly landmarks), edges are relative measurements $\mathbf{z}_{ij}$ with information matrices $\boldsymbol{\Omega}_{ij}$ from odometry, scan matching or loop closures. The maximum-a-posteriori estimate under Gaussian noise is a nonlinear least-squares problem [@cadena2016slam]:

$$\mathbf{x}^\star = \arg\min_{\mathbf{x}} \sum_{(i,j)} \mathbf{e}_{ij}(\mathbf{x}_i, \mathbf{x}_j)^\top \boldsymbol{\Omega}_{ij}\, \mathbf{e}_{ij}(\mathbf{x}_i, \mathbf{x}_j),$$ {#eq:posegraph}

where $\mathbf{e}_{ij}$ is the difference between the measured and predicted relative pose. Loop closures (recognizing a previously visited place) are what remove accumulated drift; a single false loop closure can corrupt the whole map, which is why robust back-ends matter [@cadena2016slam]. **Visual-inertial odometry** fuses camera and IMU; IMU preintegration on the manifold made this efficient enough for real time [@forster2017preint]; ORB-SLAM3 is a widely used open-source library covering visual, visual-inertial and multi-map SLAM [@campos2021orbslam3].

In a smart building the "map" is usually given by the digital twin (Chapter [-@sec:sim]), and the localization problem moves to people and assets in that map.

## Learned perception and foundation models for vision {#sec:vfm}

Modern perception stacks increasingly start from large pre-trained vision models:

- **CLIP** learns aligned image and text embeddings from image–caption pairs with a contrastive loss, enabling zero-shot classification by text prompts [@radford2021clip]; **SigLIP** replaces the softmax contrastive loss with a pairwise sigmoid loss [@zhai2023siglip].
- **DINOv2** produces general-purpose visual features by self-supervised learning, without labels [@oquab2023dinov2]. OpenVLA's vision encoder combines DINOv2 and SigLIP features [@kim2024openvla].
- **Segment Anything (SAM)** is a promptable segmentation model [@kirillov2023sam]; **SAM 2** extends it to video [@ravi2024sam2].

For 3-D scene representation, **point clouds** and voxel grids remain the workhorses; **neural radiance fields (NeRF)** represent a scene as a continuous function rendered by volume rendering [@mildenhall2020nerf], and **3D Gaussian Splatting** represents it with explicit anisotropic Gaussians that render in real time [@kerbl20233dgs]. The latter is increasingly used for reality capture of sites that feed digital twins (Chapter [-@sec:sim]).

::: {.callout-note}
**Practical note for developers.** Treat a foundation model as a feature extractor plus a fine-tuned head, evaluated on *your* camera placements and lighting. Zero-shot demos rarely reflect accuracy under a ceiling-mounted fisheye at night.
:::

## Uncertainty: calibration and out-of-distribution detection {#sec:uncertainty}

Downstream decisions need to know *how much* to trust perception. Filters provide covariances; neural networks provide scores that are often over-confident. Guo et al. showed that modern deep networks are poorly calibrated and that temperature scaling, a single parameter fitted on validation data, largely fixes calibration [@guo2017calibration]. Calibration is measured, for example, by the expected calibration error (ECE): partition predictions into confidence bins $B_m$ and compute $\mathrm{ECE} = \sum_m \frac{|B_m|}{n}\,|\mathrm{acc}(B_m) - \mathrm{conf}(B_m)|$ [@guo2017calibration]. **Out-of-distribution (OOD) detection** flags inputs unlike the training data; the maximum softmax probability is a simple baseline [@hendrycks2017ood]. In Physical AI, an OOD flag should trigger a defined behaviour (slow down, escalate), which links perception to the governance modes of Chapter [-@sec:safety].

## Key takeaways {.unnumbered}

- The input side is where difficulty and value concentrate; combine modalities with uncorrelated failure modes.
- Calibration (intrinsic, extrinsic) and time synchronization are prerequisites of fusion, not details.
- The Kalman filter is the exact Bayes filter for linear-Gaussian models; EKF, UKF and particle filters approximate the general case.
- BEV and occupancy grids are common shared spaces for mid-level fusion; MTMC tracking and re-ID are central in smart environments.
- Perception must output calibrated uncertainty, and OOD inputs must map to defined actions.

## Common pitfalls {.unnumbered}

- Fusing data with arrival timestamps; ignoring clock skew between cameras.
- Hand-tuning $\mathbf{Q}, \mathbf{R}$ without consistency checks.
- Trusting softmax scores as probabilities.
- Accepting a single loop closure without verification.
- Deploying person re-ID without a legal basis and privacy assessment.

## Review questions {.unnumbered}

1. *Why can a single pinhole camera not measure metric depth?* Projection divides by $Z$ ([@eq:pinhole]); scale is lost.
2. *What does the Kalman gain do as $R \to \infty$?* Tends to zero; the filter keeps its prediction.
3. *Why did the velocity estimate change in the worked example although only position was measured?* Through the position–velocity covariance in $\mathbf{P}_1^-$.
4. *When is a particle filter preferable to an EKF?* For multimodal or strongly non-Gaussian beliefs in low-dimensional states.
5. *What is the trade-off between early and late fusion?* Information retained vs modularity and calibration demands.
6. *What removes drift in SLAM?* Loop closures in the pose graph ([@eq:posegraph]).
7. *How is ECE computed?* Weighted average over confidence bins of $|\text{accuracy} - \text{confidence}|$.

## Suggested readings {.unnumbered}

Thrun, Burgard and Fox, chapters 2–7 [@thrun2005probabilistic]; Hartley and Zisserman, chapters 6–7 [@hartley2004mvg]; Cadena et al. on SLAM [@cadena2016slam]; Guo et al. on calibration [@guo2017calibration].
