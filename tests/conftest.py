import json
import os
import tempfile

import pytest

from .fixtures.test_cases import test_data1, test_data2


@pytest.fixture
def create_test_logs():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.log', delete=False) as f1:
        for item in test_data1:
            f1.write(json.dumps(item) + '\n')
        file1_path = f1.name

    with tempfile.NamedTemporaryFile(mode='w', suffix='.log', delete=False) as f2:
        for item in test_data2:
            f2.write(json.dumps(item) + '\n')
        file2_path = f2.name

    yield [file1_path, file2_path]

    os.unlink(file1_path)
    os.unlink(file2_path)
