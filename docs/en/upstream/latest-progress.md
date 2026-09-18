# Official progress and things to try

> Checked 2026-09-18 against official release notes, source and documentation. OpenMicroDuck has not executed these new paths locally or validated them on hardware. Revisions and primary links: [Sources and licenses](../legal/provenance-and-licenses.md).

| Progress | What it enables | Boundary |
|---|---|---|
| daemon-v0.14.1 released September 17 | Phone-triggered standing and policy start; bonded-gamepad reconnection fix while a phone is connected | Confirmed release notes, not local hardware validation |
| Real daemons against MuJoCo now on main | Develop policies, IPC, control, simulated ToF and cameras without a robot | Does not validate physical buses, BLE radio, ISP, NPU or hardware encoders |
| Multi-duck container simulation | Exercise systemd services, updater health gates and rollback | Requires Linux/systemd-nspawn for containers; native Windows is not validated here |
| Mobile-app design marked built September 17 | Wi-Fi, health, updates and actions; WebRTC for video and continuous driving | Does not establish app-store availability or tested phone compatibility |
| Laptop duckctl client | BLE discovery and information without prior Wi-Fi or SSH access | Separate from onboard robotctl |
| Training and publication pipeline | Train, export ONNX, validate and publish policies | 61 observations / 14 actions; CUDA training differs from running supplied policies |
| Public HAT hardware project | Inspect schematics, PCB, BOM and production files | Not a complete robot manufacturing package |

## Start here

- Browser only: [choose a path](../getting-started/choose-your-path.md).
- Control software: [simulation first](../getting-started/simulation-first.md).
- New movement: [training and export](../simulation/reproducible-training-and-export.md).
- Hardware replica: [implementation and acceptance](../hardware/replica-integration-guide.md).
- Official robot: [owner guide](../getting-started/official-robot-owner.md).

## Real control stack against a simulated body

Prepare Rust and a matching RL virtual environment using the official simulation instructions. These are verified command entry points, not locally tested execution results:

```bash
# From the microduck checkout; substitute your RL checkout path
export DUCK_SIM_RL=/path/to/microduck_rl
scripts/duck-sim
scripts/duck-sim status
scripts/duck-sim ctl health
scripts/duck-sim realtime
scripts/duck-sim down
```

Start with one body before `scripts/duck-sim boot 4`, which needs sudo, systemd-nspawn and mmdebstrap. Cameras add dependencies and compute cost. Insufficient real-time speed affects closed-loop stability.

The September 3 statement that daemon simulation was branch-only is historical and superseded. Existing parameter tables retain their own version baselines; this update does not silently revalidate them.
