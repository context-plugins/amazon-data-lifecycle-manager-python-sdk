from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_lifecycle_policy_error import CreateLifecyclePolicyErrorBody, create_lifecycle_policy_error_mapper
from ..errors.delete_lifecycle_policy_error import DeleteLifecyclePolicyErrorBody, delete_lifecycle_policy_error_mapper
from ..errors.get_lifecycle_policies_error import GetLifecyclePoliciesErrorBody, get_lifecycle_policies_error_mapper
from ..errors.get_lifecycle_policy_error import GetLifecyclePolicyErrorBody, get_lifecycle_policy_error_mapper
from ..errors.update_lifecycle_policy_error import UpdateLifecyclePolicyErrorBody, update_lifecycle_policy_error_mapper
from ..models.create_lifecycle_policy_response import CreateLifecyclePolicyResponse
from ..models.enums.default_policy_type import DefaultPolicyTypeOrStr
from ..models.enums.resource_type import ResourceTypeOrStr
from ..models.enums.state_get_lifecycle_policies import StateGetLifecyclePoliciesOrStr
from ..models.get_lifecycle_policies_response import GetLifecyclePoliciesResponse
from ..models.get_lifecycle_policy_response import GetLifecyclePolicyResponse
from ..models.policies_request import PoliciesRequest, PoliciesRequestDict
from ..models.policies_request_update_lifecycle_policy import (
    PoliciesRequestUpdateLifecyclePolicy,
    PoliciesRequestUpdateLifecyclePolicyDict,
)
from ..server.server import Server


class LifecyclePolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LifecyclePoliciesWithRawResponse(client, server, auth)

    def create_lifecycle_policy(
        self,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLifecyclePolicyResponse:
        """Creates an Amazon Data Lifecycle Manager lifecycle policy. Amazon Data Lifecycle Manager supports the
        following policy types: Custom EBS snapshot policy Custom EBS-backed AMI policy Cross-account copy event policy
        Default policy for EBS snapshots Default policy for EBS-backed AMIs For more information, see Default policies
        vs custom policies. If you create a default policy, you can specify the request parameters either in the request
        body, or in the PolicyDetails request structure, but not both.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException LimitExceededException ``error`` is
                ``InvalidRequestException | LimitExceededException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_lifecycle_policy(body=body, request_options=request_options))

    def delete_lifecycle_policy(
        self, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified lifecycle policy and halts the automated operations that the policy specified. For more
        information about deleting a policy, see Delete lifecycle policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException LimitExceededException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | LimitExceededException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_lifecycle_policy(policy_id, request_options=request_options))

    def get_lifecycle_policies(
        self,
        *,
        policy_ids: list[str] | None = None,
        state: StateGetLifecyclePoliciesOrStr | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        target_tags: list[str] | None = None,
        tags_to_add: list[str] | None = None,
        default_policy_type: DefaultPolicyTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLifecyclePoliciesResponse:
        """Gets summary information about all or the specified data lifecycle policies. To get complete information
        about a policy, use GetLifecyclePolicy.

        Args:
            policy_ids: The identifiers of the data lifecycle policies.
            state: The activation state.
            resource_types: The resource type.
            target_tags: The target tag for a policy. Tags are strings in the format key=value.
            tags_to_add: The tags to add to objects created by the policy. Tags are strings in the format key=value.
                These user-defined tags are added in addition to the Amazon Web Services-added lifecycle tags.
            default_policy_type: [Default policies only] Specifies the type of default policy to get. Specify one of the
                following: VOLUME - To get only the default policy for EBS snapshots INSTANCE - To get only the default
                policy for EBS-backed AMIs ALL - To get all default policies
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException LimitExceededException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | LimitExceededException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_lifecycle_policies(
                policy_ids=policy_ids,
                state=state,
                resource_types=resource_types,
                target_tags=target_tags,
                tags_to_add=tags_to_add,
                default_policy_type=default_policy_type,
                request_options=request_options,
            ),
        )

    def get_lifecycle_policy(
        self, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLifecyclePolicyResponse:
        """Gets detailed information about the specified lifecycle policy.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException LimitExceededException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | LimitExceededException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_lifecycle_policy(policy_id, request_options=request_options))

    def update_lifecycle_policy(
        self,
        policy_id: str,
        *,
        body: PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the specified lifecycle policy. For more information about updating a policy, see Modify lifecycle
        policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException LimitExceededException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | LimitExceededException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_lifecycle_policy(policy_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LifecyclePoliciesWithRawResponse:
        return self._with_raw_response


class AsyncLifecyclePolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLifecyclePoliciesWithRawResponse(client, server, auth)

    async def create_lifecycle_policy(
        self,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLifecyclePolicyResponse:
        """Creates an Amazon Data Lifecycle Manager lifecycle policy. Amazon Data Lifecycle Manager supports the
        following policy types: Custom EBS snapshot policy Custom EBS-backed AMI policy Cross-account copy event policy
        Default policy for EBS snapshots Default policy for EBS-backed AMIs For more information, see Default policies
        vs custom policies. If you create a default policy, you can specify the request parameters either in the request
        body, or in the PolicyDetails request structure, but not both.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException LimitExceededException ``error`` is
                ``InvalidRequestException | LimitExceededException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_lifecycle_policy(body=body, request_options=request_options))

    async def delete_lifecycle_policy(
        self, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified lifecycle policy and halts the automated operations that the policy specified. For more
        information about deleting a policy, see Delete lifecycle policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException LimitExceededException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | LimitExceededException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_lifecycle_policy(policy_id, request_options=request_options))

    async def get_lifecycle_policies(
        self,
        *,
        policy_ids: list[str] | None = None,
        state: StateGetLifecyclePoliciesOrStr | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        target_tags: list[str] | None = None,
        tags_to_add: list[str] | None = None,
        default_policy_type: DefaultPolicyTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLifecyclePoliciesResponse:
        """Gets summary information about all or the specified data lifecycle policies. To get complete information
        about a policy, use GetLifecyclePolicy.

        Args:
            policy_ids: The identifiers of the data lifecycle policies.
            state: The activation state.
            resource_types: The resource type.
            target_tags: The target tag for a policy. Tags are strings in the format key=value.
            tags_to_add: The tags to add to objects created by the policy. Tags are strings in the format key=value.
                These user-defined tags are added in addition to the Amazon Web Services-added lifecycle tags.
            default_policy_type: [Default policies only] Specifies the type of default policy to get. Specify one of the
                following: VOLUME - To get only the default policy for EBS snapshots INSTANCE - To get only the default
                policy for EBS-backed AMIs ALL - To get all default policies
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException LimitExceededException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | LimitExceededException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lifecycle_policies(
                policy_ids=policy_ids,
                state=state,
                resource_types=resource_types,
                target_tags=target_tags,
                tags_to_add=tags_to_add,
                default_policy_type=default_policy_type,
                request_options=request_options,
            ),
        )

    async def get_lifecycle_policy(
        self, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLifecyclePolicyResponse:
        """Gets detailed information about the specified lifecycle policy.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException LimitExceededException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | LimitExceededException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_lifecycle_policy(policy_id, request_options=request_options))

    async def update_lifecycle_policy(
        self,
        policy_id: str,
        *,
        body: PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the specified lifecycle policy. For more information about updating a policy, see Modify lifecycle
        policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException LimitExceededException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | LimitExceededException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_lifecycle_policy(policy_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLifecyclePoliciesWithRawResponse:
        return self._with_raw_response


class LifecyclePoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_lifecycle_policy(
        self,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]:
        """Creates an Amazon Data Lifecycle Manager lifecycle policy. Amazon Data Lifecycle Manager supports the
        following policy types: Custom EBS snapshot policy Custom EBS-backed AMI policy Cross-account copy event policy
        Default policy for EBS snapshots Default policy for EBS-backed AMIs For more information, see Default policies
        vs custom policies. If you create a default policy, you can specify the request parameters either in the request
        body, or in the PolicyDetails request structure, but not both.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequest | PoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLifecyclePolicyResponse],
            error_mapper=create_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def delete_lifecycle_policy(
        self, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLifecyclePolicyErrorBody]:
        """Deletes the specified lifecycle policy and halts the automated operations that the policy specified. For more
        information about deleting a policy, see Delete lifecycle policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{PolicyId}"),
            path_params=[param[str]("PolicyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def get_lifecycle_policies(
        self,
        *,
        policy_ids: list[str] | None = None,
        state: StateGetLifecyclePoliciesOrStr | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        target_tags: list[str] | None = None,
        tags_to_add: list[str] | None = None,
        default_policy_type: DefaultPolicyTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLifecyclePoliciesResponse, GetLifecyclePoliciesErrorBody]:
        """Gets summary information about all or the specified data lifecycle policies. To get complete information
        about a policy, use GetLifecyclePolicy.

        Args:
            policy_ids: The identifiers of the data lifecycle policies.
            state: The activation state.
            resource_types: The resource type.
            target_tags: The target tag for a policy. Tags are strings in the format key=value.
            tags_to_add: The tags to add to objects created by the policy. Tags are strings in the format key=value.
                These user-defined tags are added in addition to the Amazon Web Services-added lifecycle tags.
            default_policy_type: [Default policies only] Specifies the type of default policy to get. Specify one of the
                following: VOLUME - To get only the default policy for EBS snapshots INSTANCE - To get only the default
                policy for EBS-backed AMIs ALL - To get all default policies
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies"),
            query_params=[
                param[list[str] | None]("policyIds", policy_ids),
                param[StateGetLifecyclePoliciesOrStr | None]("state", state),
                param[list[ResourceTypeOrStr] | None]("resourceTypes", resource_types),
                param[list[str] | None]("targetTags", target_tags),
                param[list[str] | None]("tagsToAdd", tags_to_add),
                param[DefaultPolicyTypeOrStr | None]("defaultPolicyType", default_policy_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLifecyclePoliciesResponse],
            error_mapper=get_lifecycle_policies_error_mapper,
            request_options=request_options,
        )

    def get_lifecycle_policy(
        self, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]:
        """Gets detailed information about the specified lifecycle policy.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{PolicyId}"),
            path_params=[param[str]("PolicyId", policy_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLifecyclePolicyResponse],
            error_mapper=get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def update_lifecycle_policy(
        self,
        policy_id: str,
        *,
        body: PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLifecyclePolicyErrorBody]:
        """Updates the specified lifecycle policy. For more information about updating a policy, see Modify lifecycle
        policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/policies/{PolicyId}"),
            path_params=[param[str]("PolicyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_lifecycle_policy_error_mapper,
            request_options=request_options,
        )


class AsyncLifecyclePoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_lifecycle_policy(
        self,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]:
        """Creates an Amazon Data Lifecycle Manager lifecycle policy. Amazon Data Lifecycle Manager supports the
        following policy types: Custom EBS snapshot policy Custom EBS-backed AMI policy Cross-account copy event policy
        Default policy for EBS snapshots Default policy for EBS-backed AMIs For more information, see Default policies
        vs custom policies. If you create a default policy, you can specify the request parameters either in the request
        body, or in the PolicyDetails request structure, but not both.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequest | PoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLifecyclePolicyResponse],
            error_mapper=create_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_lifecycle_policy(
        self, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLifecyclePolicyErrorBody]:
        """Deletes the specified lifecycle policy and halts the automated operations that the policy specified. For more
        information about deleting a policy, see Delete lifecycle policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{PolicyId}"),
            path_params=[param[str]("PolicyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def get_lifecycle_policies(
        self,
        *,
        policy_ids: list[str] | None = None,
        state: StateGetLifecyclePoliciesOrStr | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        target_tags: list[str] | None = None,
        tags_to_add: list[str] | None = None,
        default_policy_type: DefaultPolicyTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLifecyclePoliciesResponse, GetLifecyclePoliciesErrorBody]:
        """Gets summary information about all or the specified data lifecycle policies. To get complete information
        about a policy, use GetLifecyclePolicy.

        Args:
            policy_ids: The identifiers of the data lifecycle policies.
            state: The activation state.
            resource_types: The resource type.
            target_tags: The target tag for a policy. Tags are strings in the format key=value.
            tags_to_add: The tags to add to objects created by the policy. Tags are strings in the format key=value.
                These user-defined tags are added in addition to the Amazon Web Services-added lifecycle tags.
            default_policy_type: [Default policies only] Specifies the type of default policy to get. Specify one of the
                following: VOLUME - To get only the default policy for EBS snapshots INSTANCE - To get only the default
                policy for EBS-backed AMIs ALL - To get all default policies
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies"),
            query_params=[
                param[list[str] | None]("policyIds", policy_ids),
                param[StateGetLifecyclePoliciesOrStr | None]("state", state),
                param[list[ResourceTypeOrStr] | None]("resourceTypes", resource_types),
                param[list[str] | None]("targetTags", target_tags),
                param[list[str] | None]("tagsToAdd", tags_to_add),
                param[DefaultPolicyTypeOrStr | None]("defaultPolicyType", default_policy_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLifecyclePoliciesResponse],
            error_mapper=get_lifecycle_policies_error_mapper,
            request_options=request_options,
        )

    async def get_lifecycle_policy(
        self, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]:
        """Gets detailed information about the specified lifecycle policy.

        Args:
            policy_id: The identifier of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{PolicyId}"),
            path_params=[param[str]("PolicyId", policy_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLifecyclePolicyResponse],
            error_mapper=get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def update_lifecycle_policy(
        self,
        policy_id: str,
        *,
        body: PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLifecyclePolicyErrorBody]:
        """Updates the specified lifecycle policy. For more information about updating a policy, see Modify lifecycle
        policies.

        Args:
            policy_id: The identifier of the lifecycle policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/policies/{PolicyId}"),
            path_params=[param[str]("PolicyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_lifecycle_policy_error_mapper,
            request_options=request_options,
        )
