from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceLocation(str, Enum):
    CLOUD = "CLOUD"
    OUTPOST = "OUTPOST"
    LOCAL_ZONE = "LOCAL_ZONE"

    __str__ = str.__str__


ResourceLocationOrStr: TypeAlias = Annotated[ResourceLocation | str, open_enum_validator(ResourceLocation)]
