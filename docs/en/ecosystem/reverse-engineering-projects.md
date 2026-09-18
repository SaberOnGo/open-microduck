# Community research methods

Community research covers assembly reconstruction, hole analysis, simulator ports and bus adaptation. Discovery does not establish validation.

- [Replica implementation](../hardware/replica-integration-guide.md)
- [Model and BOM inference](../hardware/community-bom-reconstruction.md)

[来源与许可证 / Sources and licenses](../../zh-CN/legal/provenance-and-licenses.md)

## Choosing a technical route

These distinctions come from existing research snapshots, not fresh validation of every project.

| Route | Use | Check first |
|---|---|---|
| Mechanical reconstruction (C01) | MJCF assembly, holes and BOM candidates | Inferred geometry is separate from tolerances, materials and fastener selection |
| Browser simulation (C07) | Installation-free exploration and interaction | Model/policy versions and performance; not hardware validation |
| Isaac Lab / Newton (C32) | Alternative training framework | Actuator, delay and bias alignment before parity claims |
| Genesis / ROCm (C10) | Alternative backend and AMD research | Numerical comparisons and current dependency compatibility |
| MJX / JAX (C02) | Independent reinforcement learning | Some historical tasks use 51 observations, incompatible with a 61-input policy contract |
| Other-language implementation (C26) | Model, protocol and client experiments | Protocol, input dimensions and test scope |

Decide whether the goal is inference, training or replacing control software before choosing an implementation. Compatibility needs versioned interface and test evidence.
