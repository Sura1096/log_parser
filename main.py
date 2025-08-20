import argparse
from tabulate import tabulate

from src.parser.parser import get_file_content
from src.reports.reports_dict import REPORTS


def app() -> str:
    parser = argparse.ArgumentParser(description='Log file parser')
    parser.add_argument('--file', nargs='+', required=True)
    parser.add_argument('--report', required=True)

    args = parser.parse_args()
    content = get_file_content(args.file)

    if args.report in REPORTS:
        func = REPORTS[args.report]
        answer = func(content)
        return tabulate(answer, headers='keys')
    else:
        return f'Report {args.report} does not exist.'

print(app())
