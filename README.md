<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img width="100%" src="./assets/hero-dark.svg" alt="Arman Asgharpoor Golroudbari — Robotics, state estimation and AI engineering">
  </picture>
</p>

<p align="center">
  <a href="https://armanasq.github.io/">Website</a> &nbsp;·&nbsp;
  <a href="#research-in-motion">Research</a> &nbsp;·&nbsp;
  <a href="#research-constellation">Project atlas</a> &nbsp;·&nbsp;
  <a href="#publications">Publications</a> &nbsp;·&nbsp;
  <a href="#open-source-activity">Activity</a>
</p>

I work on robotic navigation, inertial sensing and the reliability of learned state estimators. My research combines rotation geometry, sensor fusion and experimental evaluation; my engineering work includes ROS 2 systems and applied AI infrastructure.

## Research in motion

<table width="100%">
<tr>
<td width="50%" valign="top">

<a href="https://github.com/Armanasq/go2-nav-sim"><img width="100%" src="https://raw.githubusercontent.com/Armanasq/go2-nav-sim/dc638e380831cd54b92f2a7804415d397dceb9c5/media/preview.gif" alt="Recorded Go2 simulation showing the robot navigating in Gazebo"></a>

<b><a href="https://github.com/Armanasq/go2-nav-sim">Autonomous quadruped navigation</a></b>

ROS 2, Gazebo and Nav2. LiDAR–IMU odometry and a known-map navigation pipeline evaluated in simulation.

<a href="https://armanasq.github.io/go2-nav-sim/">Experiments and tutorial</a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/Armanasq/oxford-spires-cc01-ground-truth"><img width="100%" src="https://raw.githubusercontent.com/Armanasq/oxford-spires-cc01-ground-truth/03234e44a7c9bf204430deb54efa5aa73e667525/figs/fig1_before_after.png" alt="Oxford Spires scan-to-map comparison before and after the frame correction"></a>

<b><a href="https://github.com/Armanasq/oxford-spires-cc01-ground-truth">Recovering a reference trajectory</a></b>

Oxford Spires, Christ Church 01. A rigid-frame correction brings a withdrawn trajectory back into alignment with the public TLS map.

<a href="https://github.com/ori-drs/oxford_spires_dataset/issues/55">Dataset issue</a> · <a href="https://github.com/Armanasq/oxford-spires-cc01-ground-truth">Verification</a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/Armanasq/robot-state-estimation-studies/tree/main/tartanground/07_sg_odom"><img width="100%" src="https://raw.githubusercontent.com/Armanasq/robot-state-estimation-studies/94a77fb36c879aeea5699ab2d16ca0808edc0bf8/tartanground/07_sg_odom/deliverables/v2/figures/fig_v2_2_quantitative.png" alt="Recorded TartanGround experiment comparing contact-gated and ungated odometry"></a>

<b><a href="https://github.com/Armanasq/robot-state-estimation-studies/tree/main/tartanground/07_sg_odom">Contact-gated legged odometry</a></b>

TartanGround ANYmal: compare a ground-reaction-force stability gate with ungated proprioceptive odometry. One simulated trajectory.

</td>
<td width="50%" valign="top">

<a href="https://github.com/Armanasq/vio-health-monitor-ros2"><img width="100%" src="https://raw.githubusercontent.com/Armanasq/vio-health-monitor-ros2/cbc1c27e6dd169dc2c23cda37ad9e3580f9172bf/figs/auroc_test.png" alt="Held-out EuRoC visual-inertial estimator failure-detection results"></a>

<b><a href="https://github.com/Armanasq/vio-health-monitor-ros2">When state estimators fail</a></b>

EuRoC and OpenVINS. Compare covariance, feature count, inertial tilt and spectral diagnostics under camera faults.

</td>
</tr>
</table>

<sub>Figures and motion preview are from the linked repositories, pinned to their source revisions. Experimental conditions and limitations are documented with each study.</sub>

## Research constellation

<a href="#selected-repositories"><img width="100%" src="./assets/live/constellation.svg" alt="Eight current public research projects arranged by research domain"></a>

**Geometry and estimation** &nbsp; [qnav](https://github.com/Armanasq/qnav) · [6DoF IMU](https://github.com/Armanasq/End-to-End-Deep-Learning-Framework-for-Real-Time-Inertial-Attitude-Estimation-using-6DoF-IMU) · [TG-DCM research fork](https://github.com/Armanasq/TG-DCM-PINN-c1)

**Robotic systems** &nbsp; [Go2 navigation](https://github.com/Armanasq/go2-nav-sim) · [Odometry and SLAM studies](https://github.com/Armanasq/robot-state-estimation-studies)

**Reliability and evaluation** &nbsp; [VIO health](https://github.com/Armanasq/vio-health-monitor-ros2) · [LiDAR reference audit](https://github.com/Armanasq/lidar-ground-truth-audit) · [Scene-graph reliability](https://github.com/Armanasq/scene-graph-self-assessment) · [DRS-VPT](https://github.com/Armanasq/drs-vpt-self-assessment)

<sub>Connections in the atlas represent research domains, not citation or dependency relationships. Refreshed from public repository metadata.</sub>

## Publications

**2023 — Measurement**

[Generalizable end-to-end deep learning frameworks for real-time attitude estimation using 6DoF inertial measurement units](https://doi.org/10.1016/j.measurement.2023.113105)

[Implementation](https://github.com/Armanasq/End-to-End-Deep-Learning-Framework-for-Real-Time-Inertial-Attitude-Estimation-using-6DoF-IMU) · [Archived software](https://doi.org/10.5281/zenodo.7850047)

**2024 — TE-PINN preprint**

[Quaternion orientation estimation with transformer-enhanced physics-informed neural networks](https://arxiv.org/abs/2409.16214)

[Preprint companion](https://github.com/Armanasq/TE-PINN-Transformer-Enhanced-Physics-Informed-Neural-Network-Quaternion-Orientation-Estimation)

**2023 — Autonomous navigation review**

[Recent advancements in deep learning applications and methods for autonomous navigation](https://arxiv.org/abs/2302.11089) · [Literature collection](https://github.com/Armanasq/Recent-Advancements-in-Deep-Learning-Applications-and-Methods-for-Autonomous-Navigation)

[Full publication list](https://armanasq.github.io/publication/)

## Open-source activity

<img width="100%" src="./assets/live/overview.svg" alt="Public repository, original project, star and follower totals from the GitHub API">

<img width="100%" src="./assets/visuals/streak.svg" alt="Current and longest contribution streak and active days from the dated GitHub contribution calendar">

<details>
<summary>Explore the contribution calendar and recent repository activity</summary>

<img width="100%" src="./assets/visuals/contributions-3d.svg" alt="Isometric view of observed daily GitHub contributions">

<!-- activity:start -->
<table><tr><th>Date (UTC)</th><th>Public activity</th><th>Repository</th></tr>
<tr><td>2026-12-05</td><td>Pull request: merged</td><td><a href="https://github.com/Armanasq/OpenSLAM">OpenSLAM</a></td></tr>
<tr><td>2026-12-05</td><td>Pull request: merged</td><td><a href="https://github.com/Armanasq/go2-nav-sim">go2-nav-sim</a></td></tr>
<tr><td>2026-12-05</td><td>Pull request: opened</td><td><a href="https://github.com/Armanasq/lidar-ground-truth-audit">lidar-ground-truth-audit</a></td></tr>
<tr><td>2026-12-05</td><td>Pull request: merged</td><td><a href="https://github.com/Armanasq/oxford-spires-cc01-ground-truth">oxford-spires-cc01-ground-truth</a></td></tr>
<tr><td>2026-12-05</td><td>Pull request: merged</td><td><a href="https://github.com/Armanasq/vio-health-monitor-ros2">vio-health-monitor-ros2</a></td></tr>
</table>
<!-- activity:end -->

<sub>Activity and stars describe public GitHub metadata, not research quality or a complete record of work.</sub>
</details>

## Selected repositories

<details>
<summary>Research software and experimental records</summary>

<!-- featured:start -->
<table><tr><th>Project</th><th>Research area</th><th>Implementation or evidence</th></tr>
<tr><td><a href="https://github.com/Armanasq/qnav">qnav</a></td><td>Navigation library</td><td>Convention-safe NumPy attitude, coordinate frames and sensor-fusion mathematics; typed transforms and invariant tests.</td></tr>
<tr><td><a href="https://github.com/Armanasq/go2-nav-sim">Go2 navigation simulation</a></td><td>ROS 2 autonomy</td><td>Gazebo quadruped navigation, sensor-based estimation, Nav2 and documented simulation runs.</td></tr>
<tr><td><a href="https://github.com/Armanasq/robot-state-estimation-studies">Robot state-estimation studies</a></td><td>Odometry and SLAM</td><td>Controlled evaluations of recent methods with explicit ground-truth provenance, ablations and failures.</td></tr>
<tr><td><a href="https://github.com/Armanasq/vio-health-monitor-ros2">VIO health monitoring</a></td><td>Estimator diagnostics</td><td>ROS 2 fault injection and pre-registered OpenVINS evaluations on EuRoC, including negative results.</td></tr>
<tr><td><a href="https://github.com/Armanasq/oxford-spires-cc01-ground-truth">Oxford Spires trajectory recovery</a></td><td>Benchmark integrity</td><td>Independent rigid-frame correction for the withdrawn Christ Church 01 trajectory, tested against a control sequence.</td></tr>
<tr><td><a href="https://github.com/Armanasq/lidar-ground-truth-audit">LiDAR ground-truth audit</a></td><td>Evaluation methodology</td><td>Map-registration precision and metric-resolution limits using held-out scan points and split-scan registration.</td></tr>
<tr><td><a href="https://github.com/Armanasq/End-to-End-Deep-Learning-Framework-for-Real-Time-Inertial-Attitude-Estimation-using-6DoF-IMU">6DoF inertial attitude estimation</a></td><td>Published research</td><td>Research implementation accompanying the 2023 Measurement paper on generalizable end-to-end attitude estimation.</td></tr>
<tr><td><a href="https://github.com/Armanasq/drs-vpt-self-assessment">DRS-VPT self-assessment</a></td><td>Uncertainty evaluation</td><td>Archived pre-registered study of camera-to-LiDAR localisation confidence and covariance calibration on KITTI raw.</td></tr>
</table>
<!-- featured:end -->

</details>

[Teaching: KITTI dataset tutorial](https://github.com/Armanasq/kitti-dataset-tutorial) · [OxML 2023 competition](https://github.com/Armanasq/The-Health-and-Medicine-OxML-competition-track)

---

<sub>[Research atlas methodology](./docs/RESEARCH_ATLAS.md) · [Public snapshot](./data/public-snapshot.json) · [Automated refresh](./.github/workflows/profile.yml)</sub>
