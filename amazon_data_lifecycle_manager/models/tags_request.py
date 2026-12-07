from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str] = Field(alias="Tags")
    """One or more tags."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
