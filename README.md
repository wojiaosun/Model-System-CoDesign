# Model-System-CoDesign

[简体中文](README.zh-CN.md) · [Roadmap](ROADMAP.md) · [Design notes in Chinese](docs/design.zh-CN.md)

**Before training, which architectures can fit the target hardware and meet a serving budget? How does that choice change when each architecture can use its own best deployment?**

This project explores model shape and system configuration together. The intended output is a set of feasible designs with explicit quality evidence, latency, cost, memory and sensitivity to workload changes.

**Available today** — The Python example compares routed parameter budgets and expected fan-out. Full search, calibration and evaluation are [planned](ROADMAP.md).

## Joint design space

| Architecture choice | System choices to tune | What to test |
| --- | --- | --- |
| Depth, hidden size, dense FFN width | Matrix alignment, TP, pipeline partition | Deep/narrow vs shallow/wide at equal budget |
| Expert count, width, top-k, shared experts, routing groups | EP, expert TP, placement, grouped GEMM, network topology | Load skew and communication at fixed active weights |
| MHA, GQA, MQA, MLA, sliding-window and hybrid attention | KV replication, latent cache, attention DP | Capacity and latency across short and 128K contexts |
| Weight, activation and KV precision | GPU/NPU kernels, metadata and dequantization | Quality changes, measured bytes and throughput |
| Attention/FFN and prefill/decode disaggregation | Pool sizes, links, layout conversions and queues | Cost frontiers under realistic service targets |

The search will apply parameter and memory constraints, enumerate feasible layouts per architecture, then compare their best measured candidates. Missing quality scores stay unknown. A system-cost frontier can guide experiments before training.

## One FFN budget, three routing patterns

Consider a single routed SwiGLU layer with hidden size 4,096, a global batch of 128 tokens and eight expert-parallel ranks. Each expert has three weight matrices. Ignore biases, shared experts and router weights. We hold both the total and the active routed FFN weights fixed.

| Experts | Top-k | Expert width | Expected tokens per expert | Expected remote ranks per token |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 2 | 8,192 | 4 | 1.653 |
| 128 | 4 | 4,096 | 4 | 2.925 |
| 256 | 8 | 2,048 | 4 | 4.633 |

All three designs have 6,442,450,944 routed weights per layer and activate 201,326,592 per token. The last design touches about 2.8 times as many remote ranks as the first under uniform routing. **Fan-out changes even when average expert load stays constant.**

### Reproduce with Python 3

```sh
python3 examples/compare.py
```

### Where the numbers come from

Let E be expert count, K be top-k, W be expert width, H be hidden size and R be rank count. Expert placement is balanced. Each token independently samples K distinct experts uniformly, regardless of its source rank.

```text
Total routed parameters   = 3 × H × W × E
Active routed parameters  = 3 × H × W × K
Expected tokens per expert = batch × K / E
Probability of missing a given rank = C(E - E/R, K) / C(E, K)
Expected remote ranks per token = (R - 1) × (1 - probability of missing a rank)
```

Here C(n, k) counts combinations. The last expression sums the probability of touching each remote rank. A backend sending once per destination rank can use this as an estimate of logical activation copies. Group-limited routing, expert affinity and replication can all change the result. The table alone cannot rank latency or model quality.

## What we plan to build

The [roadmap](ROADMAP.md) starts with a constraint checker, then adds architecture search, hardware cost adapters and measured validation. Every frontier should explain which variables were held fixed and how each metric was obtained. Early contributions are especially useful when they include a small counterexample to an assumption above.

## Related projects

- [Inference-Performance-Modeling](https://github.com/wojiaosun/Inference-Performance-Modeling) — model and validate inference costs
- [Agent-Inference-Scheduling](https://github.com/wojiaosun/Agent-Inference-Scheduling) — schedule multi-turn agent inference

Each project has its own release cycle. This example runs independently of the other repositories.
