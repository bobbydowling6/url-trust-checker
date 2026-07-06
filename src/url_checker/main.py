import argparse
import sys
from pathlib import Path

from .api import run as run_api
from .batch import run_batch
from .checker import URLChecker, format_result
from .interactive import run_interactive


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check whether a URL is trusted or risky",
    )
    parser.add_argument("url", nargs="?", help="Single URL to check")
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Prompt for URLs interactively until you type quit",
    )
    parser.add_argument(
        "-b",
        "--batch",
        metavar="FILE",
        help="Check every URL listed in a text file (one per line)",
    )
    parser.add_argument(
        "-o",
        "--output",
        metavar="FILE",
        help="Write batch results to a CSV file (use with --batch)",
    )
    parser.add_argument(
        "--serve",
        action="store_true",
        help="Start a web API server with POST /check",
    )
    parser.add_argument("--host", default="127.0.0.1", help="API server host")
    parser.add_argument("--port", type=int, default=8000, help="API server port")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    modes = sum([bool(args.interactive), bool(args.batch), bool(args.serve)])
    if modes > 1:
        parser.error("Choose only one of --interactive, --batch, or --serve")

    if args.output and not args.batch:
        parser.error("--output can only be used with --batch")

    if args.interactive:
        run_interactive()
        return 0

    if args.batch:
        run_batch(Path(args.batch), output_path=Path(args.output) if args.output else None)
        return 0

    if args.serve:
        run_api(host=args.host, port=args.port)
        return 0

    if not args.url:
        parser.print_help()
        return 1

    result = URLChecker().learn_domain(args.url)
    print(format_result(result))
    if result.get("persisted_to"):
        print(f"Saved domain to {result['persisted_to']}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
