# Performance Measurement Methodology

**Status:** Methodology proposal. No benchmark results are claimed.

## Principles
- Publish scripts and exact commands.
- Identify test hardware and configuration.
- Run repeated trials and report distributions.
- Separate cold-start and warm-start behavior.
- Record power profile, firmware, kernel, drivers, desktop session, and services.
- Compare equivalent workloads and versions.

## Metrics
| Metric | Required context |
|---|---|
| Boot | Start/end markers, firmware, session readiness |
| Idle RAM | Settling time, services, cache, swap/zram |
| CPU idle | Sampling interval and background activity |
| App launch | Cold/warm launch and storage type |
| Build time | Source revision, cache, compiler, parallelism |
| AI throughput | Model, quantization, context, backend, tokens/sec |
| AI memory | Peak RAM/VRAM and context settings |
| Power | Device, battery health, profile, workload |

## Report format
Include hardware, firmware, OS revision, package state, test harness, exact commands, number of trials, raw output, and known confounders. Never generalize a result from one machine into a universal claim.
