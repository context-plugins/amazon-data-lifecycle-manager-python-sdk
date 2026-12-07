from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_parameters import EventParameters, EventParametersDict


class EventSource(SdkBaseModel):
    type_: Literal["MANAGED_CWE"] = Field(default="MANAGED_CWE", alias="Type")
    """The source of the event. Currently only managed CloudWatch Events rules are supported."""

    parameters: Optional[EventParameters] = Field(default=UNSET, alias="Parameters")


class EventSourceDict(TypedDict):
    type_: Literal["MANAGED_CWE"]
    parameters: NotRequired[EventParametersDict]
