from datetime import datetime
from sqlalchemy.orm import declarative_mixin

@declarative_mixin
class AuditMixin:
    """
    Optional: Can be used as a base mixin to add automatic audit fields.
    """

def stamp_create(obj, user_id: int = None, ip: str = None):
    """
    Stamp a SQLAlchemy model for creation.
    """
    if hasattr(obj, "create_id"):
        obj.create_id = user_id
    if hasattr(obj, "create_at"):
        obj.create_at = datetime.utcnow()
    if hasattr(obj, "create_ip"):
        obj.create_ip = ip
    # Ensure del_yn is 'n' on creation
    if hasattr(obj, "del_yn"):
        obj.del_yn = "n"


def stamp_update(obj, user_id: int = None, ip: str = None):
    """
    Stamp a SQLAlchemy model for update.
    """
    if hasattr(obj, "mod_id"):
        obj.mod_id = user_id
    if hasattr(obj, "mod_at"):
        obj.mod_at = datetime.utcnow()
    if hasattr(obj, "mod_ip"):
        obj.mod_ip = ip


def stamp_delete(obj, user_id: int = None, ip: str = None):
    """
    Soft delete a SQLAlchemy model by setting del_yn='y' and del_at.
    """
    if hasattr(obj, "del_yn"):
        obj.del_yn = "y"
    if hasattr(obj, "del_id"):
        obj.del_id = user_id
    if hasattr(obj, "del_at"):
        obj.del_at = datetime.utcnow()
    if hasattr(obj, "del_ip"):
        obj.del_ip = ip
