"""
Pagination utilities
"""
from typing import Generic, Optional, Sequence, Type, TypeVar
from pydantic import BaseModel
from pydantic.generics import GenericModel

DataType = TypeVar("DataType")

class Page(GenericModel, Generic[DataType]):
    """
    Pagination class for response models
    """
    items: Sequence[DataType]
    total: int
    page: int
    size: int
    pages: int
    
    @property
    def has_previous(self) -> bool:
        return self.page > 1
    
    @property
    def has_next(self) -> bool:
        return self.page < self.pages
    
    @property
    def previous_page(self) -> Optional[int]:
        if self.has_previous:
            return self.page - 1
        return None
    
    @property
    def next_page(self) -> Optional[int]:
        if self.has_next:
            return self.page + 1
        return None

def paginate(
    items: Sequence[DataType],
    total: int,
    page: int = 1,
    size: int = 10
) -> Page[DataType]:
    """
    Create a Page object
    """
    pages = (total + size - 1) // size
    return Page(
        items=items,
        total=total,
        page=page,
        size=size,
        pages=pages
    )