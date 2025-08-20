import json
import os

from ..schemas.schemas import AverageReport, FileContent


def get_file_content(files: list[str]) -> list[FileContent] | str:
    """
    Returns contents from files.

    :param files: List of files.
    :return: List of dictionaries with file contents.
    """
    json_objects = []
    for file_name in files:
        path = os.path.join('logs', file_name)
        if not os.path.exists(path):
            raise FileNotFoundError(f'File {file_name} does not exist.')
        with open(path) as file:
            for line in file:
                json_objects.append(json.loads(line))
    return json_objects


def format_answer(answer: dict[str, AverageReport]) -> list[dict[str, AverageReport]]:
    """
    Format the final report result for the tabulate method.

    :param answer: Dictionary of final report result.
    :return: List of dictionaries.
    """
    result = []
    for data in answer.values():
        result.append(data)
    return result
