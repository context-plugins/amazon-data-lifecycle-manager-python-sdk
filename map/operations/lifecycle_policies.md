<!-- Generated file — do not edit; regenerated with the SDK. -->

# LifecyclePolicies — operations

Accessor: `client.lifecycle_policies` · Source: `amazon_data_lifecycle_manager/apis/lifecycle_policies.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lifecycle_policies.create_lifecycle_policy

- **Route**: `POST /policies`
- **Auth**: `sigv4`
- **Signature**: `def create_lifecycle_policy(*, body: PoliciesRequest | PoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateLifecyclePolicyResponse`
- **Returns (raw)**: `ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]`
- **Error**: `CreateLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `LimitExceededException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesRequest` | `amazon_data_lifecycle_manager/models/policies_request.py` |
| `PoliciesRequestDict` | `amazon_data_lifecycle_manager/models/policies_request.py` |
| `CreateLifecyclePolicyResponse` | `amazon_data_lifecycle_manager/models/create_lifecycle_policy_response.py` |
| `CreateLifecyclePolicyErrorBody` | `amazon_data_lifecycle_manager/errors/create_lifecycle_policy_error.py` |
| `InvalidRequestException` | `amazon_data_lifecycle_manager/models/invalid_request_exception.py` |
| `LimitExceededException` | `amazon_data_lifecycle_manager/models/limit_exceeded_exception.py` |
| `InternalServerException` | `amazon_data_lifecycle_manager/models/internal_server_exception.py` |

### client.lifecycle_policies.delete_lifecycle_policy

- **Route**: `DELETE /policies/{PolicyId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_lifecycle_policy(policy_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_id`
- **Params**: `policy_id` — path `PolicyId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteLifecyclePolicyErrorBody]`
- **Error**: `DeleteLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLifecyclePolicyErrorBody` | `amazon_data_lifecycle_manager/errors/delete_lifecycle_policy_error.py` |
| `ResourceNotFoundException` | `amazon_data_lifecycle_manager/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_data_lifecycle_manager/models/limit_exceeded_exception.py` |
| `InternalServerException` | `amazon_data_lifecycle_manager/models/internal_server_exception.py` |

### client.lifecycle_policies.get_lifecycle_policies

- **Route**: `GET /policies`
- **Auth**: `sigv4`
- **Signature**: `def get_lifecycle_policies(*, policy_ids: list[str] | None = None, state: StateGetLifecyclePoliciesOrStr | None = None, resource_types: list[ResourceTypeOrStr] | None = None, target_tags: list[str] | None = None, tags_to_add: list[str] | None = None, default_policy_type: DefaultPolicyTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `policy_ids` — query `policyIds` · `state` — query · `resource_types` — query `resourceTypes` · `target_tags` — query `targetTags` · `tags_to_add` — query `tagsToAdd` · `default_policy_type` — query `defaultPolicyType`
- **Returns (parsed)**: `GetLifecyclePoliciesResponse`
- **Returns (raw)**: `ApiResult[GetLifecyclePoliciesResponse, GetLifecyclePoliciesErrorBody]`
- **Error**: `GetLifecyclePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StateGetLifecyclePoliciesOrStr` | `amazon_data_lifecycle_manager/models/enums/state_get_lifecycle_policies.py` |
| `ResourceTypeOrStr` | `amazon_data_lifecycle_manager/models/enums/resource_type.py` |
| `DefaultPolicyTypeOrStr` | `amazon_data_lifecycle_manager/models/enums/default_policy_type.py` |
| `GetLifecyclePoliciesResponse` | `amazon_data_lifecycle_manager/models/get_lifecycle_policies_response.py` |
| `GetLifecyclePoliciesErrorBody` | `amazon_data_lifecycle_manager/errors/get_lifecycle_policies_error.py` |
| `InvalidRequestException` | `amazon_data_lifecycle_manager/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_data_lifecycle_manager/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_data_lifecycle_manager/models/limit_exceeded_exception.py` |
| `InternalServerException` | `amazon_data_lifecycle_manager/models/internal_server_exception.py` |

### client.lifecycle_policies.get_lifecycle_policy

- **Route**: `GET /policies/{PolicyId}`
- **Auth**: `sigv4`
- **Signature**: `def get_lifecycle_policy(policy_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_id`
- **Params**: `policy_id` — path `PolicyId`
- **Returns (parsed)**: `GetLifecyclePolicyResponse`
- **Returns (raw)**: `ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]`
- **Error**: `GetLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLifecyclePolicyResponse` | `amazon_data_lifecycle_manager/models/get_lifecycle_policy_response.py` |
| `GetLifecyclePolicyErrorBody` | `amazon_data_lifecycle_manager/errors/get_lifecycle_policy_error.py` |
| `ResourceNotFoundException` | `amazon_data_lifecycle_manager/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_data_lifecycle_manager/models/limit_exceeded_exception.py` |
| `InternalServerException` | `amazon_data_lifecycle_manager/models/internal_server_exception.py` |

### client.lifecycle_policies.update_lifecycle_policy

- **Route**: `PATCH /policies/{PolicyId}`
- **Auth**: `sigv4`
- **Signature**: `def update_lifecycle_policy(policy_id: str, *, body: PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_id`
- **Params**: `policy_id` — path `PolicyId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateLifecyclePolicyErrorBody]`
- **Error**: `UpdateLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesRequestUpdateLifecyclePolicy` | `amazon_data_lifecycle_manager/models/policies_request_update_lifecycle_policy.py` |
| `PoliciesRequestUpdateLifecyclePolicyDict` | `amazon_data_lifecycle_manager/models/policies_request_update_lifecycle_policy.py` |
| `UpdateLifecyclePolicyErrorBody` | `amazon_data_lifecycle_manager/errors/update_lifecycle_policy_error.py` |
| `InvalidRequestException` | `amazon_data_lifecycle_manager/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_data_lifecycle_manager/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_data_lifecycle_manager/models/limit_exceeded_exception.py` |
| `InternalServerException` | `amazon_data_lifecycle_manager/models/internal_server_exception.py` |

