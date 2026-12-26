# Week 2 Baseline: Laptop Staging & HexHPC Transition (Q1)

- Laptop baseline (`Ashrith`, Arch Linux, kernel `7.1.5-arch1-2`, AMD Ryzen 7 5800H, 14 GiB RAM): `dd` direct read (`1.0 GiB`) measured `83.0 MB/s` in `12.9345 s` after `fio` hit a `libcrypto.so.4` mismatch.
- Target cluster baseline is pending a mounted local NVMe scratch path on `dl-gpu-a5000` (`ant59`).
