from src.adapters.company_info.adapter import CompanyInfoDBAdapter
from src.app.ports.company_info import (
    CompanyInfoDBPort,
    CompanyInfoNotFoundError,
)
from src.bootstrap.secrets import DatabaseSettings


async def test_company_info_adapter_get_company_user_info() -> None:
    settings = DatabaseSettings(
        _env_file=".env.company_info.test", _env_prefix="COMPANY_INFO_"
    )
    adapter = CompanyInfoDBAdapter(settings.url)
    await adapter.init_models()

    client_id = 101
    user_id = 202
    phone_number = "+48999888777"
    geolocation_info = {"country": "PL", "region": "mazowieckie"}
    user_feature_baselines = {"weekday_auth_avg": 3}

    await adapter.delete_company_user(client_id=client_id, user_id=user_id)
    await adapter.upsert_company_user(
        client_id=client_id,
        api_key_hash="hash",
        geolocation_info=geolocation_info,
        user_id=user_id,
        phone_number=phone_number,
        user_feature_baselines=user_feature_baselines,
    )

    port: CompanyInfoDBPort = adapter
    user_info = await port.get_company_user_info(client_id, phone_number)
    assert user_info.user_id == user_id
    assert user_info.geolocation_info == geolocation_info
    assert user_info.user_feature_baselines == user_feature_baselines


async def test_company_info_adapter_raises_not_found_for_missing_user() -> None:
    settings = DatabaseSettings(
        _env_file=".env.company_info.test", _env_prefix="COMPANY_INFO_"
    )
    adapter = CompanyInfoDBAdapter(settings.url)
    await adapter.init_models()

    missing_client_id = 999_999
    missing_user_id = 888_888
    missing_phone_number = "+48000000000"

    await adapter.delete_company_user(
        client_id=missing_client_id, user_id=missing_user_id
    )

    try:
        await adapter.get_company_user_info(
            missing_client_id, missing_phone_number
        )
        assert False, "Expected CompanyInfoNotFoundError for missing user data"
    except CompanyInfoNotFoundError:
        assert True
