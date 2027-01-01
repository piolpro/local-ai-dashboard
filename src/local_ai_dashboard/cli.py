import argparse
import sys
from .core import load_json_files, render_dashboard


def main(argv=None):
    parser = argparse.ArgumentParser(prog="local-ai-dashboard")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build")
    build.add_argument("--benchmarks", nargs="*", default=[])
    build.add_argument("--gpu")
    build.add_argument("--servers", nargs="*", default=[])
    build.add_argument("--title", default="Local AI dashboard")
    build.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    gpu_files = load_json_files([args.gpu]) if args.gpu else []
    if args.gpu and not gpu_files:
        parser.error('GPU report not found: {}'.format(args.gpu))
    gpu = gpu_files[0] if gpu_files else None
    html = render_dashboard(args.title, load_json_files(args.benchmarks), gpu, load_json_files(args.servers))
    open(args.output, "w", encoding="utf-8").write(html)
    print(args.output)
    return 0

if __name__ == "__main__":
    sys.exit(main())
