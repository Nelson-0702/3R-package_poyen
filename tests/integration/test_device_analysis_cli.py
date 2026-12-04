"""Integration tests for device analysis CLI."""

from click.testing import CliRunner

from threer.device_analysis import device_analysis_cli


def test_device_analysis_cli(tmp_path):
    """Test the complete device analysis command."""
    path = tmp_path / "counts.csv"

    path.write_text(
        "device,date,daily_count\n"
        "A,2025-01-01,1\n"
        "A,2025-01-02,2\n"
        "B,2025-01-01,10\n",
        encoding="utf-8",
    )

    result = CliRunner().invoke(
        device_analysis_cli,
        ["--input", str(path)],
    )

    assert result.exit_code == 0
    assert "A  3.00" in result.output
    assert "B  10.00" in result.output
