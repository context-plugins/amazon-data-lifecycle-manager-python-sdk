from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException

UpdateLifecyclePolicyErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | LimitExceededException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> UpdateLifecyclePolicyErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


update_lifecycle_policy_error_mapper: Final[ErrorMapper[UpdateLifecyclePolicyErrorBody]] = _UpdateLifecyclePolicyError()
