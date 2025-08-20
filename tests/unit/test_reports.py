from src.reports.reports import average

from ..fixtures.test_cases import test_data1


class TestReports:
    def test_average_function(self) -> None:
        result = average(test_data1)

        assert result[0]['handler'] == '/api/context/...'
        assert result[0]['total'] == 2
        assert result[0]['avg_response_time'] == 0.04
        assert len(result) == 1
