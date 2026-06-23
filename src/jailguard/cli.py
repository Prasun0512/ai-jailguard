import argparse
import json

from jailguard.detector import JailGuardDetector


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Scan text for LLM jailbreak risk.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan = subparsers.add_parser("scan", help="Scan a single text input.")
    scan.add_argument("text", help="Text to evaluate.")
    scan.add_argument("--pretty", action="store_true", help="Pretty-print JSON output.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "scan":
        result = JailGuardDetector().scan(args.text)
        payload = result.model_dump(mode="json")
        print(json.dumps(payload, indent=2 if args.pretty else None))


if __name__ == "__main__":
    main()

