import asyncio
import hashlib
import secrets
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.adapters.company_info.adapter import CompanyInfoDBAdapter
from src.bootstrap.secrets import DatabaseSettings


async def main() -> None:
    db_settings = DatabaseSettings(
        _env_file=".env.company_info", _env_prefix="COMPANY_INFO_"
    )
    adapter = CompanyInfoDBAdapter(db_settings.url)
    await adapter.init_models()

    api_key = secrets.token_urlsafe(32)
    api_key_hash = hashlib.sha256(api_key.encode("utf-8")).hexdigest()

    await adapter.upsert_company_user(
        client_id=1,
        api_key_hash=api_key_hash,
        geolocation_info={"country": "PL", "city": "Warsaw"},
        user_id=1,
        phone_number="+48123456789",
        user_feature_baselines={"avg_auth_hour": 10},
    )

    print(f"Generated API key (displayed only once): {api_key}")


if __name__ == "__main__":
    asyncio.run(main())
