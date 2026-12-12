from datetime import datetime

import pytest
from django.urls import resolve, reverse


@pytest.mark.parametrize(
    "value",
    [
        "2025-01-01T12:00:00",
        "2025-01-01T12:00:00+00:00",
        "2025-01-01T12:00:00.123456-03:30",
        "2025-01-01T12:00:00.123",
    ],
)
def test_review_epoch_round_trip(value, capsys):
    epoch = datetime.fromisoformat(value)
    url = reverse("slm:review", args=["ABCD", epoch])
    assert resolve(url).kwargs["epoch"] == epoch
    assert capsys.readouterr().out == ""
