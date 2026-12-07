# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDataLifecycleManagerClient](amazon_data_lifecycle_manager/client.py)

## LifecyclePolicies

> Source: [LifecyclePolicies](amazon_data_lifecycle_manager/apis/lifecycle_policies.py)

<details>
<summary><code>def create_lifecycle_policy(*, body: PoliciesRequest | PoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Data Lifecycle Manager lifecycle policy. Amazon Data Lifecycle Manager supports the following policy types: Custom EBS snapshot policy Custom EBS-backed AMI policy Cross-account copy event policy Default policy for EBS snapshots Default policy for EBS-backed AMIs For more information, see Default policies vs custom policies. If you create a default policy, you can specify the request parameters either in the request body, or in the PolicyDetails request structure, but not both.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policies.with_raw_response.create_lifecycle_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policies.with_raw_response.create_lifecycle_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PoliciesRequest](amazon_data_lifecycle_manager/models/policies_request.py) \| [PoliciesRequestDict](amazon_data_lifecycle_manager/models/policies_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;[CreateLifecyclePolicyResponse](amazon_data_lifecycle_manager/models/create_lifecycle_policy_response.py), [CreateLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/create_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLifecyclePolicyResponse](amazon_data_lifecycle_manager/models/create_lifecycle_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/create_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_data_lifecycle_manager/models/invalid_request_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_data_lifecycle_manager/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_lifecycle_policy(policy_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified lifecycle policy and halts the automated operations that the policy specified. For more information about deleting a policy, see Delete lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policies.with_raw_response.delete_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policies.with_raw_response.delete_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_id</code> | <code>str</code> | The identifier of the lifecycle policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/delete_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/delete_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_data_lifecycle_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_data_lifecycle_manager/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lifecycle_policies(*, policy_ids: list[str] | None = None, state: StateGetLifecyclePoliciesOrStr | None = None, resource_types: list[ResourceTypeOrStr] | None = None, target_tags: list[str] | None = None, tags_to_add: list[str] | None = None, default_policy_type: DefaultPolicyTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLifecyclePoliciesResponse, GetLifecyclePoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all or the specified data lifecycle policies. To get complete information about a policy, use GetLifecyclePolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policies.with_raw_response.get_lifecycle_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecyclePoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePoliciesErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policies.with_raw_response.get_lifecycle_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecyclePoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_ids</code> | <code>list&#91;str&#93; \| None</code> | The identifiers of the data lifecycle policies.<br>**Default**: <code>None</code> |
| <code>state</code> | <code>[StateGetLifecyclePoliciesOrStr](amazon_data_lifecycle_manager/models/enums/state_get_lifecycle_policies.py) \| None</code> | The activation state.<br>**Default**: <code>None</code> |
| <code>resource_types</code> | <code>list&#91;[ResourceTypeOrStr](amazon_data_lifecycle_manager/models/enums/resource_type.py)&#93; \| None</code> | The resource type.<br>**Default**: <code>None</code> |
| <code>target_tags</code> | <code>list&#91;str&#93; \| None</code> | The target tag for a policy. Tags are strings in the format key=value.<br>**Default**: <code>None</code> |
| <code>tags_to_add</code> | <code>list&#91;str&#93; \| None</code> | The tags to add to objects created by the policy. Tags are strings in the format key=value. These user-defined tags are added in addition to the Amazon Web Services-added lifecycle tags.<br>**Default**: <code>None</code> |
| <code>default_policy_type</code> | <code>[DefaultPolicyTypeOrStr](amazon_data_lifecycle_manager/models/enums/default_policy_type.py) \| None</code> | [Default policies only] Specifies the type of default policy to get. Specify one of the following: VOLUME - To get only the default policy for EBS snapshots INSTANCE - To get only the default policy for EBS-backed AMIs ALL - To get all default policies<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;[GetLifecyclePoliciesResponse](amazon_data_lifecycle_manager/models/get_lifecycle_policies_response.py), [GetLifecyclePoliciesErrorBody](amazon_data_lifecycle_manager/errors/get_lifecycle_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLifecyclePoliciesResponse](amazon_data_lifecycle_manager/models/get_lifecycle_policies_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLifecyclePoliciesErrorBody](amazon_data_lifecycle_manager/errors/get_lifecycle_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_data_lifecycle_manager/models/invalid_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_lifecycle_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_data_lifecycle_manager/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lifecycle_policy(policy_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about the specified lifecycle policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policies.with_raw_response.get_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policies.with_raw_response.get_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_id</code> | <code>str</code> | The identifier of the lifecycle policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;[GetLifecyclePolicyResponse](amazon_data_lifecycle_manager/models/get_lifecycle_policy_response.py), [GetLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/get_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLifecyclePolicyResponse](amazon_data_lifecycle_manager/models/get_lifecycle_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/get_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_data_lifecycle_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_data_lifecycle_manager/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_lifecycle_policy(policy_id: str, *, body: PoliciesRequestUpdateLifecyclePolicy | PoliciesRequestUpdateLifecyclePolicyDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified lifecycle policy. For more information about updating a policy, see Modify lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policies.with_raw_response.update_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policies.with_raw_response.update_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_id</code> | <code>str</code> | The identifier of the lifecycle policy. |
| <code>body</code> | <code>[PoliciesRequestUpdateLifecyclePolicy](amazon_data_lifecycle_manager/models/policies_request_update_lifecycle_policy.py) \| [PoliciesRequestUpdateLifecyclePolicyDict](amazon_data_lifecycle_manager/models/policies_request_update_lifecycle_policy.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/update_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateLifecyclePolicyErrorBody](amazon_data_lifecycle_manager/errors/update_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_data_lifecycle_manager/models/invalid_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_lifecycle_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_data_lifecycle_manager/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_data_lifecycle_manager/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;[ListTagsForResourceResponse](amazon_data_lifecycle_manager/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_data_lifecycle_manager/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_data_lifecycle_manager/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_data_lifecycle_manager/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_data_lifecycle_manager/models/invalid_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_lifecycle_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified tags to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>body</code> | <code>[TagsRequest](amazon_data_lifecycle_manager/models/tags_request.py) \| [TagsRequestDict](amazon_data_lifecycle_manager/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_data_lifecycle_manager/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_data_lifecycle_manager/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_data_lifecycle_manager/models/invalid_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_lifecycle_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_lifecycle_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_lifecycle_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_data_lifecycle_manager/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_data_lifecycle_manager/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_data_lifecycle_manager/models/invalid_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_lifecycle_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_lifecycle_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_lifecycle_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

