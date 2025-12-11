from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class BaseCommonSchema(BaseModel):
    create_id: Optional[int] = None
    create_ip: Optional[str] = None
    create_at: Optional[datetime] = None

    mod_id: Optional[int] = None
    mod_ip: Optional[str] = None
    mod_at: Optional[datetime] = None

    del_yn: Optional[str] = "n"
    del_id: Optional[int] = None
    del_ip: Optional[str] = None
    del_at: Optional[datetime] = None

    class Config:
        from_attributes = True
