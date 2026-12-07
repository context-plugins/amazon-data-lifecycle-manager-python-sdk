from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    code: Optional[str] = Field(default=UNSET, alias="Code")
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """Value is the type of resource for which a limit was exceeded."""


class LimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    resource_type: NotRequired[str]
