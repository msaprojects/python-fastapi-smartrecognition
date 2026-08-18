from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.event import EventModel
from app.schemas.event import EventCreate, EventUpdate, EventCreateResponse, EventUpdateResponse, EventListResponse, EventDetailResponse
from datetime import datetime

router = APIRouter(prefix="/events", tags=["events"])

# get all events data
@router.get('/', response_model=EventListResponse, status_code=status.HTTP_200_OK)
def list_events(db: Session = Depends(get_db)):
    events = db.query(EventModel).all()
    return events

# get detail of event by id
@router.get('/{event_id}', response_model=EventDetailResponse, status_code=status.HTTP_200_OK)
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(EventModel).filter(EventModel.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    return event

# create a new event
@router.post("/", response_model=EventCreateResponse, status_code=status.HTTP_201_CREATED)
def create_event(event: EventCreate, db: Session = Depends(get_db)):
    # check exisitng event
    existing_event = db.query(EventModel).filter(
        EventModel.name == event.name,
        EventModel.start_time == event.start_time,
        EventModel.end_time == event.end_time
    ).first()
    
    if existing_event:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Event with the same name and time already exists."
        )
        
    new_event = EventModel(
        name=event.name,
        description=event.description,
        address=event.address,
        start_time=event.start_time,
        end_time=event.end_time,
        is_active=event.is_active
    )
    
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    
    return new_event

# edit event data by id
@router.patch("/{event_id}", response_model=EventUpdateResponse, status_code=status.HTTP_200_OK)
def update_event(event_id: int, event_update: EventUpdate, db: Session = Depends(get_db)):
    
    # check when event has ended from now data cannot be updated
    if event_update.start_time is not None and event_update.start_time < datetime.now():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot update event that has already started."
        )
    
    event = db.query(EventModel).filter(EventModel.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    
    # update event data
    if event_update.name is not None:
        event.name = event_update.name
    if event_update.description is not None:
        event.description = event_update.description
    if event_update.address is not None:
        event.address = event_update.address
    if event_update.start_time is not None:
        event.start_time = event_update.start_time
    if event_update.end_time is not None:
        event.end_time = event_update.end_time
    if event_update.is_active is not None:
        event.is_active = event_update.is_active
    
    db.commit()
    db.refresh(event)
    
    return event