from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyLanguage(str, Enum):
    """The type of policy to create. Specify one of the following: SIMPLIFIED To create a default policy. STANDARD To
    create a custom policy."""

    SIMPLIFIED = "SIMPLIFIED"
    STANDARD = "STANDARD"

    __str__ = str.__str__


PolicyLanguageOrStr: TypeAlias = Annotated[PolicyLanguage | str, open_enum_validator(PolicyLanguage)]
