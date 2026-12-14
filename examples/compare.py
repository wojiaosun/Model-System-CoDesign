"""Compare routed FFN budgets and expected destination counts for uniform top-k."""
from math import comb

hidden, ranks, batch = 4096, 8, 128
for experts, top_k, width in [(64, 2, 8192), (128, 4, 4096), (256, 8, 2048)]:
    params = 3 * hidden * width
    per_rank = experts // ranks
    miss = comb(experts - per_rank, top_k) / comb(experts, top_k)
    remote = (ranks - 1) * (1 - miss)
    print(f"E={experts:3}  K={top_k}  width={width}  total={params * experts}  "
          f"active={params * top_k}  tokens/expert={batch * top_k / experts:.1f}  "
          f"remote ranks/token={remote:.3f}")
