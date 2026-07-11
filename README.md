# Log Analyzer

A Python-based log analysis tool that parses server logs, validates entries, generates statistics, and detects suspicious behavior.

## Features

- Parse Apache-style log files
- Validate log fields:
  - IP address
  - Timestamp
  - HTTP method
  - Status code
  - Response size
- Generate statistics:
  - Total requests
  - Unique IP count
  - Error percentage
  - Top requested endpoints
  - Requests per hour
- Detect suspicious activity:
  - Excessive failed login attemptss
- Export reports in:
  - Text format
  - JSON format

---

# Project Structure

```
.
├── main.py              # Application entry point
├── cli.py               # Command-line argument handling
├── parser.py            # Log parsing logic
├── field_parsers.py     # Field validation functions
├── entry.py             # Log entry data model
├── stats.py             # Statistics and detection logic
├── report.py            # Report generation
└── access.log           # Access log input
└── invalid.log          # Invalid log entries output
```
# Design Decisions

I decided to use a class called `Entry` to store each log's data instead of a simple dictionary. `Entry` uses `dataclass`, which automatically handles type definitions for each field (such as `timestamp`, `int`, etc.). It also allows adding functions that are specific to a log entry, such as checking whether a request has a 4xx or 5xx status code. This improves encapsulation and makes the design more scalable.

We were not allowed to store all logs together, so I needed to keep track of statistics while processing logs one by one. For this purpose, I used a class called `Stats` that stores all statistics required for the report (total requests, unique IP count, etc.). This keeps the main parser clean and improves scalability because adding new report features does not require changing the main parsing loop. Instead, only the `Stats` class needs to be updated to track additional statistics.

---

# A Problem I Faced

One of the problems I faced was validating log fields. As you know, each log contains different fields, and each field has its own validation rules. At first, I considered creating a large regular expression that handled all validation cases, but I realized that this approach would have several problems.

First, the regex would become difficult to read because of its complexity. Second, it would be hard to maintain and modify. Third, some fields require more complex validation logic that cannot be easily implemented using regular expressions (or would make the regex overly complicated).

Therefore, I kept the regex responsible only for basic parsing and extraction of fields, and I created a separate module called `field_parsers.py` for validating each field individually.

I also added a `PARSERS` dictionary in `parser.py` that maps each field to its corresponding validation function. This allowed me to easily iterate over all fields and validate them separately.

This design made it possible to generate more specific error messages. If a log entry was invalid, the program could identify exactly which fields were invalid and explain the reason for each error. These errors are stored in the `invalid.log` file, with up to three error reasons recorded for each line. If a line contains more than three errors, only `multiple errors` is recorded for convenience.

# Usage

## Basic analysis

Run the analyzer on a log file:

```bash
python main.py --action parse --file PATH_TO_ACCESS.LOG
```
## Specify invalid log output file

By default, invalid lines are saved into:

```
invalid.log
```

You can change the output file:

```bash
python main.py --action parse --file access.log --error-log errors.log
```

Invalid entries contain:

- Line number
- Error description
- Original log line

---

# Report Options

## Top endpoints

The default report shows the top 10 requested endpoints.

Change the number of displayed endpoints:

```bash
python main.py --action parse --file access.log --top 20
```

## Suspicious IP detection

The analyzer detects IP addresses with many failed login attempts.

Default threshold:

```
10 failed login attempts
```

Change the threshold:

```bash
python main.py --action parse --file access.log --suspicious-threshold 50
```

# JSON Output

Reports can be generated in JSON format.

Example:

```bash
python main.py --action parse --file access.log --format json
```

# Full Example

A complete analysis command:

```bash
python main.py --action parse --file access.log --format json
```
```
Parsing...
Parsing finished
Summary:
Time taken: 8.072 seconds
Invalid lines: 4956
========================================
LOG REPORT
========================================

Basic Statistics
----------------------------------------
Total requests: 495044
Unique IPs: 4001
Errors: 51075
Error percentage: 10.32%

Top 10 Endpoints
----------------------------------------
/: 146302
/products: 87685
/api/search: 48842
/cart: 34181
/login: 31658
/static/app.js: 29249
/static/style.css: 24299
/health: 14549
/api/checkout: 9807
/products/9820: 20

Suspicious IPs:
----------------------------------------
21.67.75.144: 7464 failed login attempts

Requests per hour
----------------------------------------
00:00 -> 51026
01:00 -> 50971
02:00 -> 50975
03:00 -> 50705
04:00 -> 50847
05:00 -> 51002
06:00 -> 50809
07:00 -> 50844
08:00 -> 50912
09:00 -> 36953
10:00 -> 0
11:00 -> 0
12:00 -> 0
13:00 -> 0
14:00 -> 0
15:00 -> 0
16:00 -> 0
17:00 -> 0
18:00 -> 0
19:00 -> 0
20:00 -> 0
21:00 -> 0
22:00 -> 0
23:00 -> 0
```

# Command-Line Help

To see all available options:

```bash
python main.py --help
```

Example:

```
usage: main.py [-h] --action {parse} --file FILE [--error-log ERROR_LOG] [--top TOP]
               [--suspicious-threshold SUSPICIOUS_THRESHOLD] [--format {text,json}]

Log analyzer

options:
  -h, --help            show this help message and exit
  --action {parse}      Action to perform
  --file FILE           Input log file
  --error-log ERROR_LOG
                        Invalid lines output file
  --top TOP             Number of top endpoints to show
  --suspicious-threshold SUSPICIOUS_THRESHOLD
                        Number of failed logins before an IP is suspicious
  --format {text,json}  Output format
```


