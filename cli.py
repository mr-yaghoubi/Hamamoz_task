import argparse


def create_parser():
    cli = argparse.ArgumentParser(
        description="Log analyzer"
    )

    cli.add_argument(
        "--action",
        required=True,
        choices=["parse"],
        help="Action to perform"
    )

    cli.add_argument(
        "--file",
        required=True,
        help="Input log file"
    )

    cli.add_argument(
        "--error-log",
        default="invalid.log",
        help="Invalid lines output file"
    )

    cli.add_argument(
        "--top",
        type=int,
        default=10,
        help="Number of top endpoints to show"
    )

    cli.add_argument(
        "--suspicious-threshold",
        type=int,
        default=10,
        help="Number of failed logins before an IP is suspicious"
    )

    cli.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format"
    )

    return cli


def parse_args():
    cli = create_parser()
    return cli.parse_args()