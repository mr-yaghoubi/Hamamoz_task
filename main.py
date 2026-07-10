import parser
from report import make_report

filename = input("Input filename: ")

stats = parser.parse_file(filename)
make_report(stats)

