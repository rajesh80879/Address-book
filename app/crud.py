from sqlmodel import Session, select
from typing import List, Optional
from .models import Address
from .schemas import AddressCreate, AddressUpdate


def create_address(session: Session, addr_in: AddressCreate, user_id: str) -> Address:
    """
    Create a new address linked to a specific user.
    """
    address = Address.from_orm(addr_in)
    address.user_id = user_id
    session.add(address)
    session.commit()
    session.refresh(address)
    return address


def get_address(
    session: Session, address_id: str, user_id: Optional[str] = None
) -> Optional[Address]:
    """
    Retrieve an address by ID.
    If user_id is provided, ensure the address belongs to that user.
    """
    address = session.get(Address, address_id)
    if not address:
        return None
    if user_id and address.user_id != user_id:
        return None
    return address


def list_addresses(session: Session, user_id: Optional[str] = None) -> List[Address]:
    """
    List all addresses.
    If user_id is provided, only return addresses owned by that user.
    """
    query = select(Address)
    if user_id:
        query = query.where(Address.user_id == user_id)
    return session.exec(query).all()


def update_address(
    session: Session,
    address_id: str,
    addr_in: AddressUpdate,
    user_id: Optional[str] = None,
) -> Optional[Address]:
    """
    Update an existing address.
    If user_id is provided, verify ownership first.
    """
    address = session.get(Address, address_id)
    if not address:
        return None
    if user_id and address.user_id != user_id:
        return None

    update_data = addr_in.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(address, key, value)

    session.add(address)
    session.commit()
    session.refresh(address)
    return address


def delete_address(
    session: Session, address_id: str, user_id: Optional[str] = None
) -> bool:
    """
    Delete an address by ID.
    If user_id is provided, verify ownership before deletion.
    """
    address = session.get(Address, address_id)
    if not address:
        return False
    if user_id and address.user_id != user_id:
        return False

    session.delete(address)
    session.commit()
    return True
