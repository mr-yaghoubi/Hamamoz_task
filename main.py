import parser
from cli import parse_args
from report import make_report


def main():
    args = parse_args()

    try:
        if args.action == "parse":
            stats = parser.parse_file(
                args.file,
                args.error_log
            )

        make_report(
            stats,
            top=args.top,
            suspicious_threshold=args.suspicious_threshold,
            output_format=args.format)

    except FileNotFoundError as e:
        print(f"File not found: {e.filename}")

    except PermissionError as e:
        print(f"Permission denied: {e.filename}")

    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()