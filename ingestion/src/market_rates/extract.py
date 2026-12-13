import json
import boto3

from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


API_URL = (
    "https://api.frankfurter.app/latest"
    "?from=EUR&to=USD,GBP,INR"
)

S3_BUCKET = "market-rates-raw-2026-xxxxx"
AWS_REGION = "eu-west-3"


def fetch_exchange_rates() -> dict:
    """Fetch exchange rates from Frankfurter."""

    request = Request(
        API_URL,
        headers={"User-Agent": "market-rates-data-platform/1.0"},
    )

    try:
        with urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))

    except URLError as exc:
        raise RuntimeError(f"API request failed: {exc}") from exc

    if not data.get("rates"):
        raise ValueError("API returned no exchange rates")

    if data.get("base") != "EUR":
        raise ValueError("Unexpected base currency")

    for currency, rate in data["rates"].items():
        if not isinstance(rate, (int, float)) or rate <= 0:
            raise ValueError(f"Invalid rate for {currency}")

    return data


def save_raw_data(data: dict) -> Path:
    """Save raw API response locally."""

    timestamp = datetime.now(timezone.utc)

    output_dir = (
        Path("data/raw/frankfurter")
        / f"ingestion_date={timestamp:%Y-%m-%d}"
    )

    output_dir.mkdir(parents=True, exist_ok=True)

    filename = f"exchange_rates_{timestamp:%H%M%S}Z.json"
    output_path = output_dir / filename

    record = {
        "source": "Frankfurter API",
        "ingested_at_utc": timestamp.isoformat(),
        "response": data,
    }

    output_path.write_text(
        json.dumps(record, indent=4),
        encoding="utf-8",
    )

    return output_path


def upload_to_s3(file_path: Path) -> str:
    """Upload raw JSON file to Amazon S3."""

    s3 = boto3.client(
        "s3",
        region_name=AWS_REGION,
    )

    date_partition = file_path.parent.name

    object_key = (
        f"raw/frankfurter/{date_partition}/{file_path.name}"
    )

    s3.upload_file(
        str(file_path),
        S3_BUCKET,
        object_key,
        ExtraArgs={"ContentType": "application/json"},
    )

    return f"s3://{S3_BUCKET}/{object_key}"


def main():
    print("Starting market rates ingestion...")

    data = fetch_exchange_rates()
    print("Exchange rates fetched successfully.")

    output_path = save_raw_data(data)
    print(f"Saved locally: {output_path}")

    s3_uri = upload_to_s3(output_path)
    print(f"Uploaded to S3: {s3_uri}")

    print(f"Market date: {data['date']}")
    print(f"Rates: {data['rates']}")

    print("Ingestion completed successfully!")


if __name__ == "__main__":
    main()
