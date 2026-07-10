import re
from datetime import datetime

def validate_ip(value):
    parts = value.split(".")

    if len(parts) != 4:
        raise ValueError(f"Invalid IP address: {value}")

    for part in parts:
        if not part.isdigit() or not 0 <= int(part) <= 255:
            raise ValueError(f"Invalid IP address: {value}")

    return value

def parse_timestamp(value):
    TIMESTAMP_FORMAT = "%d/%b/%Y:%H:%M:%S %z"

    try:
        timestamp = datetime.strptime(value, TIMESTAMP_FORMAT)
        return timestamp
    
    except ValueError:
        raise ValueError(f"Invalid timestamp: {value}")
    
def validate_method(value):
    VALID_METHODS = {"GET", "POST", "PUT", "DELETE"}

    if value not in VALID_METHODS:
        raise ValueError(f"Invalid HTTP method: {value}")

    return value

def validate_http_version(value):
    VERSION_PATTERN = re.compile(r"(?:\d\.\d|\d)")
    if not VERSION_PATTERN.fullmatch(value):
        raise ValueError(f"Invalid HTTP version: {value}")

    return value
    
def parse_status(value):
    try:
        status = int(value)

        if not 100 <= status <= 599:
            raise ValueError(f"Invalid status code: {value}")

        return status

    except ValueError:
        raise ValueError(f"Status code is not a number: {value}")
    
def parse_bytes(value):
    if value == '-':
        return None
    
    try:
        sent_bytes = int(value)
        return sent_bytes

    except ValueError:
        raise ValueError(f"Sent bytes is not a number: {value}")
    
def dummy_parser(value):
    return value