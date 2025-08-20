from ..parser.parser import format_answer
from ..schemas.schemas import AverageReport, FileContent


def average(content: list[FileContent]) -> list[dict[str, AverageReport]]:
    """
    Generates a report with average response time.

    :param content: List of dictionaries with file contents.
    :return: Dictionary with final report.
    """
    answer = {}
    for item in content:
        if item['url'] not in answer:
            answer[item['url']] = {
                'handler': item['url'],
                'total': 1,
                'avg_response_time': item['response_time'],
            }
        else:
            answer[item['url']]['total'] += 1
            answer[item['url']]['avg_response_time'] += item['response_time']

    for data in answer.values():
        data['avg_response_time'] = round(data['avg_response_time'] / data['total'], 3)

    return format_answer(answer)
