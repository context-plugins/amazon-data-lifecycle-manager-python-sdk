from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidRequestExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    code: Optional[str] = Field(default=UNSET, alias="Code")
    required_parameters: Optional[list[str]] = Field(default=UNSET, alias="RequiredParameters")
    """The request omitted one or more required parameters."""

    mutually_exclusive_parameters: Optional[list[str]] = Field(default=UNSET, alias="MutuallyExclusiveParameters")
    """The request included parameters that cannot be provided together."""


class InvalidRequestExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    required_parameters: NotRequired[list[str]]
    mutually_exclusive_parameters: NotRequired[list[str]]
