"""Unit tests for device analysis."""

import pytest

from threer.device_analysis import mean_per_device


def test_mean_per_device(tmp_path):
    """Test the mean daily count for each device."""
    path = tmp_path / "counts.csv"

    path.write_text(
        "device,date,daily_count\n"
        "A,2025-01-01,1\n"
        "A,2025-01-02,2\n"
        "B,2025-01-01,10\n",
        encoding="utf-8",
    )

    result = mean_per_device(path)

    assert result["A"] == pytest.approx(3)
    assert result["B"] == pytest.approx(10)
