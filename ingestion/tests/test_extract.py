
import json
from io import BytesIO
from unittest.mock import Mock

import pytest

from market_rates import extract


def test_fetch_exchange_rates(monkeypatch):
    """Test API response processing without calling the real API."""

    api_response = {
        "base": "EUR",
        "date": "2026-12-11",
        "rates": {
            "USD": 1.17,
            "GBP": 0.87,
            "INR": 105.0
        }
    }

    monkeypatch.setattr(
        extract,
        "urlopen",
        lambda request, timeout: BytesIO(
            json.dumps(api_response).encode("utf-8")
        )
    )

    result = extract.fetch_exchange_rates()

    assert result["base"] == "EUR"
    assert "USD" in result["rates"]


def test_fetch_rejects_empty_rates(monkeypatch):
    """Test validation of an invalid API response."""

    api_response = {
        "base": "EUR",
        "date": "2026-12-11",
        "rates": {}
    }

    monkeypatch.setattr(
        extract,
        "urlopen",
        lambda request, timeout: BytesIO(
            json.dumps(api_response).encode("utf-8")
        )
    )

    with pytest.raises(ValueError):
        extract.fetch_exchange_rates()


def test_save_raw_data(tmp_path, monkeypatch):
    """Test local JSON file creation."""

    monkeypatch.chdir(tmp_path)

    data = {
        "base": "EUR",
        "date": "2026-12-11",
        "rates": {"USD": 1.17}
    }

    output_path = extract.save_raw_data(data)

    assert output_path.exists()

    saved_data = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert saved_data["response"] == data
    assert saved_data["source"] == "Frankfurter API"
    assert "ingested_at_utc" in saved_data


def test_upload_to_s3(tmp_path, monkeypatch):
    """Test S3 upload without making a real AWS request."""

    mock_s3 = Mock()

    monkeypatch.setattr(
        extract.boto3,
        "client",
        lambda *args, **kwargs: mock_s3
    )

    file_path = tmp_path / "ingestion_date=2026-12-13"
    file_path.mkdir()

    json_file = file_path / "exchange_rates_test.json"
    json_file.write_text('{"base": "EUR"}')

    result = extract.upload_to_s3(json_file)

    expected_key = (
        "raw/frankfurter/"
        "ingestion_date=2026-12-13/"
        "exchange_rates_test.json"
    )

    assert result == f"s3://{extract.S3_BUCKET}/{expected_key}"

    mock_s3.upload_file.assert_called_once_with(
        str(json_file),
        extract.S3_BUCKET,
        expected_key,
        ExtraArgs={"ContentType": "application/json"}
    )
