from fastapi import APIRouter, Depends, HTTPException, Query, status
from typing import List
from sqlmodel import Session
from .. import schemas, crud, utils
from ..db import get_session
from ..auth import get_current_user
from ..models import User
from ..exceptions import not_found
from ..logger import success_logger, error_logger

router = APIRouter(prefix="/addresses", tags=["addresses"])


@router.post(
    "/", response_model=schemas.AddressRead, status_code=status.HTTP_201_CREATED
)
def create_address(
    addr_in: schemas.AddressCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new address owned by the logged-in user.
    """
    try:
        addr = crud.create_address(session, addr_in, user_id=current_user.id)
        success_logger.info(f"User {current_user.username} created address {addr.id}")
        return addr
    except Exception as e:
        error_logger.exception("Failed to create address")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/", response_model=List[schemas.AddressRead])
def list_addresses(
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    """
    Return all addresses belonging to the logged-in user.
    """
    try:
        addresses = crud.list_addresses(session, user_id=current_user.id)
        success_logger.info(
            f"User {current_user.username} retrieved {len(addresses)} addresses"
        )
        return addresses
    except Exception as e:
        error_logger.exception("Failed to list addresses")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/near", response_model=List[schemas.AddressRead])
def addresses_near(
    lat: float = Query(..., description="Latitude of reference point"),
    lon: float = Query(..., description="Longitude of reference point"),
    radius_km: float = Query(5.0, description="Radius in kilometers (default 5 km)"),
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    """
    Return all addresses owned by the logged-in user that are within
    a given radius of the provided (lat, lon) coordinates.
    Uses the Haversine formula for distance calculation.
    """
    try:
        all_addresses = crud.list_addresses(session, user_id=current_user.id)
        nearby = []
        for a in all_addresses:
            dist = utils.haversine_distance_km(lat, lon, a.latitude, a.longitude)
            if dist <= radius_km:
                nearby.append(a)

        success_logger.info(
            f"User {current_user.username} found {len(nearby)} nearby addresses within {radius_km} km of ({lat}, {lon})"
        )
        return nearby
    except Exception as e:
        error_logger.exception("Failed to fetch nearby addresses")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/{address_id}", response_model=schemas.AddressRead)
def get_address(
    address_id: str,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    """
    Get a specific address if it belongs to the logged-in user.
    """
    addr = crud.get_address(session, address_id, user_id=current_user.id)
    if not addr:
        error_logger.error(
            f"User {current_user.username} tried to access address {address_id} not owned by them"
        )
        raise not_found("Address not found or not owned by user")

    success_logger.info(f"User {current_user.username} accessed address {address_id}")
    return addr


@router.put("/{address_id}", response_model=schemas.AddressRead)
def update_address(
    address_id: str,
    addr_in: schemas.AddressUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    """
    Update an existing address owned by the logged-in user.
    """
    try:
        addr = crud.get_address(session, address_id, user_id=current_user.id)
        if not addr:
            raise not_found("Address not found or not owned by user")

        updated_addr = crud.update_address(session, address_id, addr_in)
        success_logger.info(
            f"User {current_user.username} updated address {address_id}"
        )
        return updated_addr
    except Exception as e:
        error_logger.exception("Failed to update address")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(
    address_id: str,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    """
    Delete an address owned by the logged-in user.
    """
    try:
        addr = crud.get_address(session, address_id, user_id=current_user.id)
        if not addr:
            raise not_found("Address not found or not owned by user")

        crud.delete_address(session, address_id)
        success_logger.info(
            f"User {current_user.username} deleted address {address_id}"
        )
        return {}
    except Exception as e:
        error_logger.exception("Failed to delete address")
        raise HTTPException(status_code=500, detail="Internal Server Error")
