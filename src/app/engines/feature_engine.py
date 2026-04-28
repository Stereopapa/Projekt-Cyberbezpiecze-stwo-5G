from src.app.shared.contracts import AuthContext, FeatureSet
from src.app.ports.company_info import CompanyInfoDBPort
from src.app.ports.orange_port import OrangeCamaraPort
from datetime import datetime


class FeatureEngine:
    def __init__(self, orange: OrangeCamaraPort, company_info: CompanyInfoDBPort):
        self.orange = orange
        self.company_info = company_info

    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        company_user_info = await self.company_info.get_company_user_info(
            company_id=ctx.company_id, phone_number=ctx.phone_number
        )
        sim_swap_str: str = await self.orange.retrieve_sim_swap_date(
            ctx.phone_number
        )
        sim_swap_date: datetime = datetime.fromisoformat(sim_swap_str)
        return FeatureSet(
            last_sim_swap_date=int(sim_swap_date.timestamp()),
            user_feature_baselines=company_user_info.user_feature_baselines,
            geolocation_info=company_user_info.geolocation_info,
        )
