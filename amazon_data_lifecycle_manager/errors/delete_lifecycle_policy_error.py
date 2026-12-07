from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException

DeleteLifecyclePolicyErrorBody: TypeAlias = (
    ResourceNotFoundException | LimitExceededException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteLifecyclePolicyErrorBody:
        match status_code:
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_lifecycle_policy_error_mapper: Final[ErrorMapper[DeleteLifecyclePolicyErrorBody]] = _DeleteLifecyclePolicyError()
