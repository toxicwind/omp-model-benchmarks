# omp-model-benchmarks

Raw model catalog dumps and live tool-call benchmarks for the **omp** coding
agent's multi-provider LLM brain (freeinference + NVIDIA + others). Captured
2026-11-16 so a fresh box (or a confused agent) can see which models work,
how fast, and what the provider catalogs actually contain — without
re-querying.

## Layout

```
omp-model-benchmarks/
├── README.md
├── benchmarks/    ← live tool-call round-trip results
├── catalogs/      ← provider model catalog dumps
└── tooling/       ← helper scripts
```

## Benchmarks (`benchmarks/`)

Live tool-call round-trips: each model did a real tool-call round-trip
(write file + read back) via `omp -p --auto-approve`. `wall_ms` = full round
trip.

| File | What |
|------|------|
| `bench.json` | Main benchmark (all models, wall_ms, status) |
| `bench_deepseek.txt` | deepseek-v4-flash latency |
| `bench_nemotron.txt` | nemotron latency |
| `bench_qwen.txt` | qwen latency |
| `bench_supervl.txt` | super-vl latency |

## Catalogs (`catalogs/`)

Provider model catalog dumps.

| File | What |
|------|------|
| `nv-models.json` | NVIDIA model catalog (raw list) |
| `nv-ids.txt` | NVIDIA model IDs (plain list) |
| `omp-all.json` | Full omp model registry dump |
| `omp-global.json` | Global omp model config |
| `omp-models-list.json` | omp models list snapshot |
| `omp_models.txt` | omp models (plain text) |
| `m2.json` / `m3.json` / `m4.json` / `final.json` | Model list snapshots at successive points |

## Tooling (`tooling/`)

| File | What |
|------|------|
| `gen_todo_json.py` | Generate TODO JSON |
| `validate_todo.py` | Validate TODO JSON |

## Key findings (from `benchmarks/bench.json`)

| Model | Provider | Role | Round-trip | Status |
|-------|----------|------|-----------|--------|
| deepseek-v4-flash | freeinference | default | ~6.4s | ✅ |
| qwen3.6-35b | freeinference | smol/plan/commit/task/advisor/tiny | ~9.6s | ✅ |
| nemotron-3.5-lightning-30b-a3b | nvidia | slow | ~6.4s | ✅ |
| nemotron-3.5-super-vl-120b-a12b | nvidia | vision | ~6.9s | ✅ (real-image describe) |
| gemma-3-12b-it | nvidia | (rejected) | — | ❌ 404 — not available to this NVIDIA account |

Retry policy: freeinference → nvidia on 429 (freeinference allows 1 concurrent
request); fallback on usage-limit, revert on cooldown-expiry.

## Security note

The NVIDIA API key used to query the catalog is **not** committed here (and
should never be). It lives in the omp config / keyring only.

## Related repos

- [**omp-windows**](https://github.com/toxicwind/omp-windows) — the live omp
  configs (`config/omp/`) these catalogs feed; `docs/NIM-PROVIDER.md` has the
  NVIDIA NIM provider setup.
- [**diskaudit**](https://github.com/toxicwind/diskaudit) — the disk migration
  + fresh-install toolkit (this data was gathered during that prep).
- [**win11-clean-install-prep**](https://github.com/toxicwind/win11-clean-install-prep)
  — the driver staging + NVIDIA 610.88 decision for the same reinstall.

## License

MIT