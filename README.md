# local-ai-dashboard

Self-contained local dashboard for model servers, GPU utilization, benchmark history and health checks.

![CI](https://github.com/piolpro/local-ai-dashboard/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`local-ai-dashboard` generates a static HTML dashboard from benchmark, GPU and server-check JSON files. It has no JavaScript dependencies or cloud assets, making it suitable for offline/local-first AI workstations.

## Features

- Static dependency-free HTML generation
- Benchmark comparison cards and tables
- GPU inventory and server health sections
- Evidence links back to source JSON
- Can be regenerated in CI or cron

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
local-ai-dashboard build --benchmarks bench/*.json --gpu gpu-report.json --output dashboard.html
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
