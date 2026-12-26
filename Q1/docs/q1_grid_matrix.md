# Week 4: Token-Length Grid and Independent Object-Count Matrix (Q1)

## 1. Objective
Decouple total restored KV bytes ($n \cdot \beta$) from object-count overhead ($k(n)$) when fitting:
$$T(n) = n \cdot \frac{\beta}{B_{\text{eff}}} + k(n) \cdot \tau_{\text{obj}} + \tau_0$$

## 2. Token-Length Grid ($n$) and VRAM Headroom (RTX A5000, 24,564 MiB)

| Token Length $n$ | Qwen2.5-7B-Instruct KV (MiB) | Qwen2.5-3B-Instruct KV (MiB) | $k$ (chunk 16) | $k$ (chunk 64) | $k$ (chunk 256) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1,024 | 56.0 | 36.0 | 64 | 16 | 4 |
| 2,048 | 112.0 | 72.0 | 128 | 32 | 8 |
| 4,096 | 224.0 | 144.0 | 256 | 64 | 16 |
| 8,192 | 448.0 | 288.0 | 512 | 128 | 32 |
| 16,384 | 896.0 | 576.0 | 1,024 | 256 | 64 |
| 32,768 | 1,792.0 | 1,152.0 | 2,048 | 512 | 128 |

- **Qwen2.5-7B-Instruct (BF16):** ~14.2 GiB weights + ~1.75 GiB KV at 32K ≈ ~16.0 GiB total.
- **Qwen2.5-3B-Instruct (BF16):** ~6.1 GiB weights + ~1.13 GiB KV at 32K ≈ ~7.2 GiB total.

## 3. Infrastructure & Alignment Notes
- Machine-readable spec: `configs/q1_grid.json`.
- `nvme0n1` remains unmounted under diskless Warewulf 4 on `ant59`; HexHPC support is paused until Jan. 7.
- Review chunk granularities and context lengths with Raghav and Madhav prior to Week 5 harness execution.
