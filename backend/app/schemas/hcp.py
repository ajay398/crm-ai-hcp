from pydantic import BaseModel, ConfigDict, EmailStr, Field


class HCPBase(BaseModel):
    first_name: str = Field(min_length=2, max_length=100)
    last_name: str = Field(min_length=2, max_length=100)
    specialty: str = Field(min_length=2, max_length=100)
    hospital: str = Field(min_length=2, max_length=255)
    city: str = Field(min_length=2, max_length=100)
    state: str = Field(min_length=2, max_length=100)
    phone: str | None = None
    email: EmailStr | None = None


class HCPCreate(HCPBase):
    pass


class HCPUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    specialty: str | None = None
    hospital: str | None = None
    city: str | None = None
    state: str | None = None
    phone: str | None = None
    email: EmailStr | None = None


class HCPResponse(HCPBase):
    id: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)