import os
from unittest.mock import patch

import pytest

from src.parser.parser import get_file_content


class TestParser:
    def test_get_file_content_valid(self, create_test_logs) -> None:
        temp_directory = create_test_logs

        with patch('src.parser.parser.os.path.join') as mock_join:

            def mock_join_side_effect(*args):
                if len(args) > 1 and any(arg in args[1] for arg in ['test', '.log']):
                    for file_path in temp_directory:
                        if args[1] in file_path:
                            return file_path
                import os as real_os

                return real_os.path.join(*args)

            mock_join.side_effect = mock_join_side_effect

            result = get_file_content([os.path.basename(temp_directory[0]), os.path.basename(temp_directory[1])])

        assert len(result) == 4
        assert isinstance(result, list)
        assert all(isinstance(item, dict) for item in result)

    def test_get_file_content_invalid(self) -> None:
        with pytest.raises(FileNotFoundError, match='File invalid.log does not exist.'):
            get_file_content(['invalid.log'])
