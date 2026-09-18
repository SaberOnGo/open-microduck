# Replica implementation and acceptance

> Baseline: 2026-09-18, C01 / H01. Community hardware reports have not been reproduced by OpenMicroDuck. Attribution, revisions and adaptation licensing: [Sources and licenses](../legal/provenance-and-licenses.md).

Select the actuator route before ordering parts. Similar dimensions do not establish horn, connector, protocol or policy compatibility.

| Area | XL330 route | HD-1910-C001 route |
|---|---|---|
| Mechanics | Match the public model revision; inspect meshes before printing | Use matching modified parts and trial-fit a joint first |
| Software | Official actuator path uses Dynamixel Protocol 2 | Adapt protocol, registers, direction and feedback units |
| Power | Follow the exact actuator model rating, not simulated voltage ranges | Verify ratings, protections, full-charge voltage and transient margin |
| Policy | Match model and runtime contracts | Update mass, inertia and actuator dynamics before training and validation |
| Evidence | Readable code/models do not validate a replica | Reported bus bring-up and sit/stand motion do not establish RL walking or whole-robot safety |

## Assembly and electronics

Bind the part list to actuator, horn and mechanical revisions. MJCF transforms reconstruct assembly relationships; world-coordinate assembly meshes are not automatically manufacturing-ready parts. Inferred holes only identify fastener candidates: verify lengths, inserts, bearing fits and interference by measurement and trial assembly. Weigh modified parts, batteries and wiring and update individual body mass properties.

The RPI Robot HAT has a public KiCad 9 project and production files (H01). Check board revision, pinout, connectors and power. This does not establish a complete production robot BOM. Community IMU-bridge work still has connector/firmware gaps; a working 3.3 V rail does not prove ID 200 protocol or coordinate transforms. An alternative I2C IMU needs a software backend, timestamps and orientation/latency validation.

On Radxa bring-up, check board, image and bootloader versions and UART ownership. Inspect boot logs before assuming a missing network connection is a Wi-Fi problem. For USB actuator interfaces, verify polarity, ground, logic levels and the documented power-up sequence for the actual hardware revision.

## Acceptance sequence

| Stage | Required evidence |
|---|---|
| One actuator | Model, firmware, ID, baud and register snapshot; configuration survives restart |
| Joint calibration | Mechanical zero, direction, offset and limits; supported, small motions in both directions agree with the model |
| Complete bus | All 15 IDs, read/write latency, timeout/checksum counts, sustained logs and recovery fit the control-cycle budget |
| Supported poses | Sit/stand, stop, torque release and recovery under current-limited conditions; test stopping separately from power removal |
| IMU | Drift, mounting transform, tilt directions, timestamps and detectable dropped samples |
| Walking preparation | Dynamic identification, updated model, policy replay and failure exit before protected physical policy tests |

Mechanical zero and standing pose are different. Mirrored joints need independently verified signs. Fourteen joints enter the movement policy; the mouth remains separate.

## Data before training

Collect body masses, centres of mass, inertia, axes, limits and foot material. Measure tracking, delay, friction, backlash and temperature across directions, amplitudes, loads and voltages. Record bus and policy latency, jitter, packet loss and recovery. Measure battery-side and bus-side voltage drops under load. Unloaded tests cannot establish loaded dynamics; vendor stall torque is not continuous output, and uncalibrated load registers are not torque in N·m.

See [BOM inference](community-bom-reconstruction.md), [calibration](../getting-started/hardware-bringup-and-calibration.md) and [hardware-variant simulation](../simulation/hardware-variant-simulation.md).
