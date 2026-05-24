import math

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    LoadRequest,
    LoadResponse,
    PaginatedPeople,
    PersonDetail,
    PersonListItem,
)
from app.services.person_service import PersonService

router = APIRouter(prefix="/api/people", tags=["people"])


def get_service(db: Session = Depends(get_db)) -> PersonService:
    return PersonService(db)


@router.get("", response_model=PaginatedPeople)
def list_people(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    service: PersonService = Depends(get_service),
):
    items, total = service.list_paginated(page, page_size)
    total_pages = math.ceil(total / page_size) if total else 0
    return PaginatedPeople(
        items=[PersonListItem.model_validate(item) for item in items],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.post("/load", response_model=LoadResponse)
def load_people(
    body: LoadRequest,
    service: PersonService = Depends(get_service),
):
    if body.count < 1:
        raise HTTPException(status_code=400, detail="Количество должно быть больше 0")
    if body.count > 100_000:
        raise HTTPException(status_code=400, detail="Слишком большое количество")
    loaded = service.load_from_api(body.count)
    return LoadResponse(loaded=loaded, total_in_db=service.count())


@router.get("/random", response_model=PersonDetail)
def random_person(service: PersonService = Depends(get_service)):
    person = service.get_random()
    if person is None:
        raise HTTPException(status_code=404, detail="В базе нет людей")
    return PersonDetail.model_validate(person)


@router.get("/{person_id}", response_model=PersonDetail)
def get_person(person_id: int, service: PersonService = Depends(get_service)):
    person = service.get_by_id(person_id)
    if person is None:
        raise HTTPException(status_code=404, detail="Человек не найден")
    return PersonDetail.model_validate(person)
