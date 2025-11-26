from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.application.shemas.contact import ContactResponseDTO, ContactCreateDTO
from src.application.shemas.lead import LeadResponseDTO
from src.application.shemas.operator import OperatorResponseDTO, OperatorCreateDTO, OperatorUpdateDTO
from src.application.shemas.source import SourceResponseDTO, SourceCreateDTO
from src.infrastructure.sqlite.connection import get_db_session
from src.services.contact import ContactService
from src.services.destribuiton import DistributionService
from src.services.lead import LeadService
from src.services.operator import OperatorService
from src.services.operator_weight import OperatorWeightService
from src.services.source import SourceService

ROUTER = APIRouter(prefix="/api/v1")


@ROUTER.post("/operators", response_model=OperatorResponseDTO)
def create_operator(data: OperatorCreateDTO, db: Session = Depends(get_db_session)):
    service = OperatorService(db)
    return service.create_operator(data)


@ROUTER.get("/operators", response_model=List[OperatorResponseDTO])
def list_operators(db: Session = Depends(get_db_session)):
    service = OperatorService(db)
    return service.list_operators()


@ROUTER.patch("/operators/{operator_id}", response_model=OperatorResponseDTO)
def update_operator(operator_id: int, data: OperatorUpdateDTO, db: Session = Depends(get_db_session)):
    service = OperatorService(db)
    try:
        return service.update_operator(operator_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@ROUTER.post("/sources", response_model=SourceResponseDTO)
def create_source(data: SourceCreateDTO, db: Session = Depends(get_db_session)):
    service = SourceService(db)
    return service.create_source(data)


@ROUTER.get("/sources", response_model=List[SourceResponseDTO])
def list_sources(db: Session = Depends(get_db_session)):
    service = SourceService(db)
    return service.list_sources()


@ROUTER.post("/sources/{source_name}/weights")
def set_source_weights(
    source_name: str,
    weights_data: List[dict],
    db: Session = Depends(get_db_session),
):
    source_service = SourceService(db)
    source = source_service.get_source_by_name(source_name)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")

    weight_service = OperatorWeightService(db)
    weight_service.set_weights_for_source(source.id, weights_data)
    return {"status": "ok"}


@ROUTER.post("/contacts", response_model=ContactResponseDTO)
def create_contact_endpoint(data: ContactCreateDTO, db: Session = Depends(get_db_session)):
    try:
        service = DistributionService(db)
        return service.register_contact(data.external_id, data.source_name)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@ROUTER.get("/leads", response_model=List[LeadResponseDTO])
def list_leads(db: Session = Depends(get_db_session)):
    service = LeadService(db)
    leads = service.list_leads()
    return [LeadResponseDTO.model_validate(lead) for lead in leads]


@ROUTER.get("/contacts", response_model=List[ContactResponseDTO])
def list_contacts(db: Session = Depends(get_db_session)):
    service = ContactService(db)
    return service.list_contacts()