import json
from pathlib import Path

# Standard MHA/GQA formula: beta = 2 (K and V) * layers * kv_heads * head_dim * dtype_bytes
MODELS = [
    {
        "role": "main_model_A",
        "name": "Qwen/Qwen2.5-7B-Instruct",
        "num_hidden_layers": 28,
        "num_key_value_heads": 4,
        "head_dim": 128,
        "dtype": "bf16",
        "dtype_bytes": 2,
    },
    {
        "role": "second_model_B",
        "name": "Qwen/Qwen2.5-3B-Instruct",
        "num_hidden_layers": 36,
        "num_key_value_heads": 2,
        "head_dim": 128,
        "dtype": "bf16",
        "dtype_bytes": 2,
    },
]

def main() -> None:
    rows = []
    for m in MODELS:
        beta_bytes = (
            2
            * m["num_hidden_layers"]
            * m["num_key_value_heads"]
            * m["head_dim"]
            * m["dtype_bytes"]
        )
        rows.append({**m, "beta_bytes_per_token": beta_bytes})

    out_path = Path("results/week03_pins/candidate_beta.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(rows, indent=2) + "\n")

    for r in rows:
        mib_per_1k = r["beta_bytes_per_token"] * 1024 / (1024**2)
        print(
            f"{r['role']}: {r['name']} ({r['dtype']}) -> "
            f"{r['beta_bytes_per_token']} bytes/token ({mib_per_1k:.2f} MiB per 1K tokens)"
        )

if __name__ == "__main__":
    main()
