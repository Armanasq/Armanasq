# Robotics, state estimation & AI engineering

Research and engineering at the intersection of inertial navigation, sensor fusion, robotic perception and autonomous systems. My public work spans numerical libraries, ROS 2 simulation, estimator diagnostics and empirical evaluations of navigation methods. The focus is explicit coordinate conventions, reproducible experiments and evidence-backed claims.

[Research website](https://armanasq.github.io/) · [Selected research](#research-and-engineering) · [Publications](#publications-and-research-material)

## Research and engineering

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

The projects above are ordered by research relevance, not stars or recent commit activity. Each links to its current public repository.

## Publications and research material

- **Inertial attitude estimation:** [Measurement, 2023](https://doi.org/10.1016/j.measurement.2023.113105) · [Research implementation](https://github.com/Armanasq/End-to-End-Deep-Learning-Framework-for-Real-Time-Inertial-Attitude-Estimation-using-6DoF-IMU) · [Software DOI](https://doi.org/10.5281/zenodo.7850047).
- **Autonomous navigation:** [Literature review and companion material](https://github.com/Armanasq/Recent-Advancements-in-Deep-Learning-Applications-and-Methods-for-Autonomous-Navigation).
- **Physics-informed attitude estimation:** [TE-PINN preprint companion](https://github.com/Armanasq/TE-PINN-Transformer-Enhanced-Physics-Informed-Neural-Network-Quaternion-Orientation-Estimation). The repository is a research note, not a released software package.
- **Scene-graph reliability:** [Preregistered object-level self-assessment study](https://github.com/Armanasq/scene-graph-self-assessment).

## Teaching and competition work

[KITTI dataset tutorial](https://github.com/Armanasq/kitti-dataset-tutorial) · [OxML Health and Medicine competition](https://github.com/Armanasq/The-Health-and-Medicine-OxML-competition-track).

## Research practice

- Separate measured results from simulator demonstrations and proposed capabilities.
- Specify reference frames, sensor inputs, data splits, upstream revisions and ground-truth provenance.
- Preserve preregistrations, negative results, methodological deviations and limitations alongside the implementation.

<details>
<summary>Public repository activity and provenance</summary>

<!-- activity:start -->
<table><tr><th>Date (UTC)</th><th>Public activity</th><th>Repository</th></tr>
<tr><td>2026-12-05</td><td>Pull request: merged</td><td><a href="https://github.com/Armanasq/Armanasq">Armanasq</a></td></tr>
<tr><td>2026-12-05</td><td>Reviewed pull request</td><td><a href="https://github.com/Armanasq/Armanasq">Armanasq</a></td></tr>
<tr><td>2026-12-05</td><td>Pull request: opened</td><td><a href="https://github.com/Armanasq/Armanasq">Armanasq</a></td></tr>
<tr><td>2026-12-03</td><td>Created branch or tag</td><td><a href="https://github.com/Armanasq/go2-nav-sim">go2-nav-sim</a></td></tr>
<tr><td>2026-12-03</td><td>Pushed code</td><td><a href="https://github.com/Armanasq/C-Bot">C-Bot</a></td></tr>
</table>
<!-- activity:end -->

This activity sample is not a measure of research quality or a complete contribution history. [Snapshot methodology](docs/RESEARCH_ATLAS.md) · [Public API snapshot](data/public-snapshot.json) · [Refresh workflow](.github/workflows/profile.yml).

</details>
