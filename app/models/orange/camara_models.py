from pydantic import BaseModel, RootModel, Field


class PhoneNumber(RootModel[str]):
    root: str = Field(pattern=r"^\+[1-9][0-9]{4,14}$")


class CreateCheckSimSwap(BaseModel):
    phoneNumber: PhoneNumber
    maxAge: int


class CheckSimSwapInfo(BaseModel):
    swapped: bool


class CreateSimSwapDate(BaseModel):
    phoneNumber: PhoneNumber


class SimSwapInfo(BaseModel):
    latestSimChange: str | None


class OrangeErrorInfo(BaseModel):
    code: str
    message: str
    status: int
