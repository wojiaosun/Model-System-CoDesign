# Roadmap · Model-System-CoDesign

[README](README.md) · [中文介绍](README.zh-CN.md) · [技术设计与实验](docs/design.zh-CN.md)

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

## v0.4 · Attention and precision / 注意力、长上下文与量化

- [ ] Compare MHA/GQA/MQA, compressed MLA state and windowed or hybrid layers across prompt lengths. Include TP replication and paging.
- [ ] Explore depth, width and aligned matrix shapes. Test weight, activation and KV precision independently.
- [ ] Record scale overhead, dequantization, fallback kernels and device-specific support.

**验收**　复现 128K 手算表，区分逻辑 KV 和每卡峰值。在至少两种上下文负载下记录可行并发与架构排名变化，标出缺少微基准的配置。

## v0.5 · Placement and disaggregation / 跨硬件与解耦部署

- [ ] Optimize each architecture over TP, PP, DP, EP and expert placement for each device profile.
- [ ] Compare attention/FFN splitting with prefill/decode splitting separately before testing both together.
- [ ] Hold total devices and service targets fixed. Retain per-layer activation transport and per-request KV transfer as separate costs.

**验收**　报告每个平台上候选布局、最忙链路与实测覆盖范围，保留因容量、形状或算子支持被淘汰的方案及原因。

## v1.0 · Quality constraints / 模型质量约束

- [ ] Attach evaluation results with checkpoint, training budget and evaluation protocol.
- [ ] Compare quality and measured cost only within comparable cohorts. Preserve missing values.

**Gate** — Demonstrate a quality-constrained frontier or explicitly identify why evidence is insufficient. Changing architecture requires fresh evidence about quality and routing.

**交付目标**　导出实验清单、质量证据、Pareto 前沿与下一批上机候选，分别标注理论值、校准估计和实测结果。缺少质量数据时只交付系统成本前沿。

## First issue / 第一个任务

For four experts on two equally populated ranks with top-2 routing, enumerate the six possible expert pairs. Five touch the remote rank. Turn the expected value of 5/6 into a unit test and cover the one-rank edge case.
