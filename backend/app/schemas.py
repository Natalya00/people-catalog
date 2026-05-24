from pydantic import BaseModel, ConfigDict


class PersonListItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    gender: str
    first_name: str
    last_name: str
    phone: str
    email: str
    address: str


class PersonDetail(PersonListItem):
    raw_data: dict


class PaginatedPeople(BaseModel):
    items: list[PersonListItem]
    total: int
    page: int
    page_size: int
    total_pages: int


class LoadRequest(BaseModel):
    count: int


class LoadResponse(BaseModel):
    loaded: int
    total_in_db: int
