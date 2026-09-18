# OpenMicroDuck

[简体中文（默认）](README.md) | **English**

**From your first step in the browser to a biped on your desk.**

A practical guide to Microduck simulation, control software, learning and hardware replication.

OpenMicroDuck turns public Microduck information into a practical reference: what the robot contains, how its software works, how the movement AI is trained and deployed, and which details are still unknown.

> OpenMicroDuck is not affiliated with or endorsed by Pollen Robotics or Hugging Face. It does not claim that Microduck is open-source hardware. Public evidence shows an open software stack, while a complete production design package is not available. The RPI Robot HAT has a public hardware project; this does not establish that the complete robot is open hardware.

## Latest progress · September 18, 2026

- Official daemon-v0.14.1: phone standing/policy-start routes and a gamepad reconnection fix.
- Real daemon/MuJoCo simulation is now on main, including multi-duck development paths.
- New replica implementation guide: actuator routes, electronics, acceptance and training data.

[Progress and verification boundaries](docs/en/upstream/latest-progress.md) · [Build a replica](docs/en/hardware/replica-integration-guide.md)

## Try it online in 30 seconds — no installation

Open the [official Pollen Robotics Microduck Sandbox](https://huggingface.co/spaces/pollen-robotics/microduck-simulator), move with the arrow keys or `WASD`, and press `Space` to reset.

This runs an already-trained official policy. It needs no Python, CUDA, or physical robot, and it is not retraining. New to those words? Start with the [Beginner Glossary](docs/en/getting-started/glossary.md).

## Microduck in 20 seconds

```text
Camera ──► vision AI ──────────────┐
ToF ────► obstacle geometry ───────┼──► behavior decision
Other sensors ─────────────────────┘      “walk / look / kick”
                                              │
                                              ▼
                                      movement RL policy
                                      61 inputs → 14 actions
                                              │
                                              ▼
                                     safety + motor control
                                              │
                                              ▼
                                           15 motors
```

The standard walking policy does **not** directly consume camera images or the raw 8×8 ToF frame. Camera perception, ToF processing, high-level behavior, movement AI, and motor control are separate layers.

## Start by choosing your path

| Goal | Difficulty | Start here |
|---|---:|---|
| See it move online | 0 | [Official Sandbox](https://huggingface.co/spaces/pollen-robotics/microduck-simulator) |
| Understand robotics and RL | 1 | [Beginner Glossary](docs/en/getting-started/glossary.md) |
| Run an existing policy locally | 2 | [Simulation First](docs/en/getting-started/simulation-first.md) |
| Study a Microduck-compatible hardware variant in simulation | 3 | [Hardware Variant Simulation](docs/en/simulation/hardware-variant-simulation.md) |
| Train or modify a behavior | 3 | [Training and ONNX Export](docs/en/simulation/reproducible-training-and-export.md) |
| Use an official production robot | 2 | [Official Robot Owner Guide](docs/en/getting-started/official-robot-owner.md) |
| Build a public research replica | 5 | [Public Reproduction Roadmap](docs/en/getting-started/public-reproduction-roadmap.md) |

Not sure about computer, GPU, account, or cost requirements? Read [Choose Your Path](docs/en/getting-started/choose-your-path.md). If something failed, use [Beginner Troubleshooting](docs/en/getting-started/troubleshooting.md).

## Four numbers to remember

| Number | Meaning |
|---:|---|
| **15** | physical motor IDs in the current runtime |
| **14** | joints controlled by the locomotion policy |
| **61** | standard movement-policy input width |
| **50 Hz** | movement-control frequency |

## Documentation

### Hardware

- [Replica implementation: mechanics, electronics and acceptance](docs/en/hardware/replica-integration-guide.md)

- [Hardware Parameter Reference](docs/en/hardware/parameter-reference.md)
- [Structure and Assembly Map](docs/en/hardware/structure-and-assembly-map.md)
- [Public Hardware / BOM Status](docs/en/hardware/public-bom.md)
- [Electronics, Buses, Sensors, and Power](docs/en/hardware/electronics-and-buses.md)
- [Community BOM Reconstruction](docs/en/hardware/community-bom-reconstruction.md)

### Software

- [How the Microduck Software Fits Together](docs/en/software/runtime-architecture.md)
- [Control Loop: How the Robot Moves](docs/en/software/control-loop-and-sensor-dataflow.md)
- [Autonomous Brain and High-Level Behavior](docs/en/software/autonomous-brain.md)
- [Kinematics and Odometry](docs/en/software/kinematics-and-odometry.md)
- [`robotd` Hardware Protocol](docs/en/software/robotd-hardware-protocol.md)
- [Hardware Bring-up and Calibration](docs/en/getting-started/hardware-bringup-and-calibration.md)

### Simulation and learning

- [Path, Computer, GPU, and Cost Requirements](docs/en/getting-started/choose-your-path.md)
- [Beginner Glossary](docs/en/getting-started/glossary.md)
- [Beginner Troubleshooting](docs/en/getting-started/troubleshooting.md)
- [Simulation and Reinforcement Learning](docs/en/simulation/model-and-rl.md)
- [Hardware Variant Simulation](docs/en/simulation/hardware-variant-simulation.md)
- [Policy Catalog and Switching](docs/en/simulation/policy-catalog-and-switching.md)
- [Reproducible Training and ONNX Export](docs/en/simulation/reproducible-training-and-export.md)
- [Sim-to-Real Parameter Reference](docs/en/simulation/sim-to-real-parameter-reference.md)

### Tools

- [Upstream Parameter Diff Tool](tools/upstream-diff/README.md)

### Sources and research status

- [Official Specification Baseline](docs/en/product/official-specifications.md)
- [Open Questions and Source Conflicts](docs/en/research/open-questions-and-conflicts.md)
- [Upstream Version Matrix](docs/en/upstream/version-matrix.md)
- [Sources and Evidence Map](docs/en/sources.md)
- [Full Documentation Index](docs/en/README.md)

## Evidence labels

OpenMicroDuck separates:

- **Official product spec** — public product-level statements;
- **Official source** — directly visible in official code/docs;
- **Official simulation model** — values from released simulation assets;
- **Community reconstruction** — public third-party derivation;
- **Measured** — reproducible physical measurement;
- **Unresolved** — not enough public evidence yet.

Unknown values stay unknown instead of being guessed.

## Public-only rule

Do not submit confidential, leaked, private, or otherwise non-public engineering information. Third-party assets must have compatible rights and attribution.

See [Research Guidelines](docs/en/research-guidelines.md), [Contributing](CONTRIBUTING.md), and [Provenance and Licensing](docs/en/legal/provenance-and-licenses.md).
