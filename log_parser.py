import re
import field_parsers

LOG_PATTERN = re.compile(
    r'^(?P<ip>\S+) '
    r'(?P<ident>\S+) '
    r'(?P<user>\S+) '   
    r'\[(?P<timestamp>[^\]]+)\] '
    r'"(?P<method>\S+) '
    r'(?P<url>\S+) '
    r'HTTP/(?P<http_version>\S+)" '
    r'(?P<status>\S+) '
    r'(?P<bytes>\S+) '
    r'"(?P<referrer>[^"]*)" '
    r'"(?P<user_agent>[^"]*)"$'
)

PARSERS = {
    'ip' : field_parsers.validate_ip,
    'ident' : field_parsers.dummy_parser,
    'user' : field_parsers.dummy_parser,
    'timestamp' : field_parsers.parse_timestamp,
    'method' : field_parsers.validate_method,
    'url' : field_parsers.dummy_parser,
    'http_version' : field_parsers.validate_http_version,
    'status' : field_parsers.parse_status,
    'bytes' : field_parsers.parse_bytes,
    'referrer' : field_parsers.dummy_parser,
    'user_agent' : field_parsers.dummy_parser
}


def parse_file(filename, error_log_filename="error.log"):
    print("Parsing...")
    with open(filename, "r") as f, open(error_log_filename, "w") as err:

        for line_number, line in enumerate(f, start=1):
            try:
                data = parse_line(line)

            except RuntimeError as e:
                print(f"Runtime Error: {e}")
                break

            except ValueError as e:
                err.write(
                    f"Line {line_number}: {e}\n"
                    f"  {line.strip()}\n\n"
                )
                continue

    print("Parsing finished")

def parse_line(line):
    line = line.strip()
    match = LOG_PATTERN.fullmatch(line)
    if not match:
        raise ValueError("Invalid format")
    
    data = match.groupdict()
    errors = []

    for field, value in data.items():
        parser = PARSERS.get(field)

        if parser is None:
            raise RuntimeError(f"No parsers for {field}")
        try:
            data[field] = parser(value)
        except ValueError as e:
            errors.append(str(e))

    if errors:
        if len(errors) > 3:
            message = "multiple errors"
        else:
            message = " - ".join(errors)
        raise ValueError(message)

    return data