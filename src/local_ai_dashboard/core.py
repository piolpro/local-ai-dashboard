import glob
import html
import json
import os
import time


def load_json_files(patterns):
    files = []
    for pattern in patterns:
        matched = sorted(glob.glob(pattern)) or ([pattern] if os.path.exists(pattern) else [])
        for path in matched:
            try:
                files.append((path, json.load(open(path, encoding="utf-8"))))
            except (OSError, json.JSONDecodeError):
                files.append((path, {"error": "unreadable or invalid JSON"}))
    return files


def esc(value):
    return html.escape(str(value))


def benchmark_rows(reports):
    rows = []
    for path, report in reports:
        summary = report.get("summary", report)
        rows.append({"source": path, "name": report.get("name") or report.get("model") or os.path.basename(path), "ttft": summary.get("ttft_p50", summary.get("ttft_seconds", 0)), "tps": summary.get("tokens_per_second_mean", summary.get("tokens_per_second", 0)), "runs": summary.get("runs", 1)})
    return rows


def render_benchmark_table(rows):
    lines = ["<table><thead><tr><th>Benchmark</th><th>TTFT p50</th><th>Tokens/s</th><th>Runs</th><th>Source</th></tr></thead><tbody>"]
    for row in rows:
        lines.append("<tr><td>{}</td><td>{:.3f}s</td><td>{:.2f}</td><td>{}</td><td><code>{}</code></td></tr>".format(esc(row["name"]), float(row["ttft"]), float(row["tps"]), esc(row["runs"]), esc(row["source"])))
    lines.append("</tbody></table>")
    return "\n".join(lines)


def render_dashboard(title, benchmark_reports=None, gpu_report=None, server_reports=None):
    benchmark_reports = benchmark_reports or []
    server_reports = server_reports or []
    sections = []
    rows = benchmark_rows(benchmark_reports)
    if rows:
        sections.append("<section><h2>Benchmarks</h2>{}</section>".format(render_benchmark_table(rows)))
    if gpu_report:
        sections.append("<section><h2>GPU inventory</h2><pre>{}</pre></section>".format(esc(json.dumps(gpu_report[1], indent=2))))
    if server_reports:
        rendered = "".join("<details><summary>{}</summary><pre>{}</pre></details>".format(esc(path), esc(json.dumps(data, indent=2))) for path, data in server_reports)
        sections.append("<section><h2>Server checks</h2>{}</section>".format(rendered))
    if not sections:
        sections.append("<section><p>No reports supplied.</p></section>")
    return """<!doctype html><html><head><meta charset='utf-8'><title>{}</title><style>body{{font-family:system-ui;margin:2rem;background:#0f172a;color:#e2e8f0}}table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #334155;padding:.5rem;text-align:left}}section{{margin:1.5rem 0;padding:1rem;background:#111827;border-radius:12px}}pre{{white-space:pre-wrap}}code{{color:#93c5fd}}</style></head><body><h1>{}</h1><p>Generated {} UTC. Static local report; no external assets.</p>{}</body></html>""".format(esc(title), esc(title), time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), "\n".join(sections))
