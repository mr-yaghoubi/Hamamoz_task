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

    return cli


def parse_args():
    cli = create_parser()
    return cli.parse_args()