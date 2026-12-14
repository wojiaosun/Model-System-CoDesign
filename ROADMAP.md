# Roadmap · Model-System-CoDesign

[README](README.md) · [中文介绍](README.zh-CN.md)

## v0.1 · Budget checker / 架构预算检查

- [x] Compare three MoE layer designs at fixed total and active routed FFN budgets.
- [ ] Define a layer specification with explicit scopes for routed, shared and router weights.
- [ ] Validate dimensions, top-k, expert placement divisibility and rank constraints.
- [ ] Add a dense FFN reference and distinguish per-layer from whole-model quantities.

**Gate** — Reproduce all three example rows. Enumerate every top-k combination for a small case and match its mean fan-out against the formula. Reject impossible configurations with a reason.

## v0.2 · Joint search / 架构与并行策略搜索

- [ ] Enumerate feasible candidates over expert count, width, top-k, TP and EP.
- [ ] Export a table with budget deviations, per-rank memory assumptions and expected fan-out.
- [ ] Compare uniform, group-limited and skewed routing. Separate assumptions from observations.

**Gate** — Publish a small exhaustive grid and a reproducible Pareto frontier. Test that every excluded feasible point is dominated or tied. Preserve ties with different layout constraints.

## v0.3 · Hardware costs / 硬件成本校准

- [ ] Specify a versioned cost interface for layer shape, layout, topology and routing scenario.
- [ ] Keep an analytical backend usable offline. Accept optional measured adapters and label their calibration range.
- [ ] Compare candidate rankings against measured layer runs on a held-out grid.

**Gate** — Publish timings with backend versions, hardware, data type, batch and measurement variance. Report ranking errors and the latency penalty of choosing the estimated winner. Never substitute fan-out for measured latency.

## v0.4 · Quality constraints / 模型质量约束

- [ ] Attach evaluation results with checkpoint, training budget and evaluation protocol.
- [ ] Compare quality and measured cost only within comparable cohorts. Preserve missing values.

**Gate** — Demonstrate a quality-constrained frontier or explicitly identify why evidence is insufficient. Changing architecture requires fresh evidence about quality and routing.

## First issue / 第一个任务

For four experts on two equally populated ranks with top-2 routing, enumerate the six possible expert pairs. Five touch the remote rank. Turn the expected value of 5/6 into a unit test and cover the one-rank edge case.
