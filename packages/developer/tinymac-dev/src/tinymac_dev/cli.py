"""Command-line interface for tinymac developer environments."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .backend import (
    DeveloperEnvironmentError,
    create_environment,
    doctor,
    environment_status,
    list_environments,
    remove_environment,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tinymac-dev",
        description="Create and manage isolated, user-owned Fedora Toolbox environments.",
    )
    parser.add_argument("--version", action="version", version=f"tinymac-dev {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("doctor", help="check whether Toolbox and Podman are available")
    commands.add_parser("list", help="list Toolbox development environments")

    create = commands.add_parser("create", help="create an isolated development environment")
    create.add_argument("name", help="environment name (letters, digits, dot, underscore, hyphen)")
    create.add_argument("--image", help="optional OCI image reference for Toolbox")

    status = commands.add_parser("status", help="inspect the state of one environment")
    status.add_argument("name")

    remove = commands.add_parser("remove", help="remove an environment after confirmation")
    remove.add_argument("name")
    remove.add_argument("--yes", action="store_true", help="skip the interactive confirmation")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "doctor":
            checks = doctor()
            for name, available, detail in checks:
                marker = "OK" if available else "MISSING"
                print(f"{marker:7} {name}: {detail}")
            return 0 if all(item[1] for item in checks) else 2

        if args.command == "list":
            print(list_environments())
            return 0

        if args.command == "create":
            print(create_environment(args.name, args.image))
            return 0

        if args.command == "status":
            print(f"{args.name}: {environment_status(args.name)}")
            return 0

        if args.command == "remove":
            if not args.yes:
                answer = input(f"Remove Toolbox environment '{args.name}'? [y/N] ").strip().lower()
                if answer not in {"y", "yes"}:
                    print("Cancelled.")
                    return 0
            print(remove_environment(args.name))
            return 0

        parser.error("Unknown command")
    except DeveloperEnvironmentError as exc:
        print(f"tinymac-dev: error: {exc}", file=sys.stderr)
        return 2
    return 0
