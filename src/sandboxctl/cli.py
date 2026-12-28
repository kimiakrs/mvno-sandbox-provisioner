"""Command-line entry point for the local sandbox lab."""
"""receives commands from users"""

#we use argparse for processing our command-line arguments, it helps python to understand what the user has entered.
import argparse
from importlib.metadata import version


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="sandboxctl",
        description="Local MVNO sandbox lab. Provisioning commands are planned for M05.",
    )
    release = version("mvno-sandbox-provisioner")
    parser.add_argument("--version", action="version", version=f"%(prog)s {release}")
    parser.parse_args()
    parser.print_help()
    return 0
