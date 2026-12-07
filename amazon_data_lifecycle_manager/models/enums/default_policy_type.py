from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultPolicyType(str, Enum):
    VOLUME = "VOLUME"
    INSTANCE = "INSTANCE"
    ALL = "ALL"

    __str__ = str.__str__


DefaultPolicyTypeOrStr: TypeAlias = Annotated[DefaultPolicyType | str, open_enum_validator(DefaultPolicyType)]
