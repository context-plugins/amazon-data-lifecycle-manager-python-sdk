from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    code: Optional[str] = Field(default=UNSET, alias="Code")
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """Value is the type of resource that was not found."""

    resource_ids: Optional[list[str]] = Field(default=UNSET, alias="ResourceIds")
    """Value is a list of resource IDs that were not found."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    resource_type: NotRequired[str]
    resource_ids: NotRequired[list[str]]
