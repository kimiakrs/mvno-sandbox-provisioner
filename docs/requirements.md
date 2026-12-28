# LAB-03 · Local MVNO sandbox requirements

Specification for [M00 issue 1](https://github.com/kimiakrs/mvno-sandbox-provisioner/issues/1). These examples specify future behavior. No tests have run yet.

## Developer workflow

A developer needs to test a prepaid top-up while a second test uses the same fictional subscriber. Both tests must run on one Docker host without editing templates, choosing ports or resetting shared data.

Trusted local developers use the Python CLI to select an approved YAML template. Terraform manages Docker resources with separate state per sandbox. SQLite records identity, status, resource reservations and UTC expiry. Administrators with Docker access are trusted. This lab does not provide a security boundary against a hostile host administrator.

Use fictional data and local mocks only. Keep PostgreSQL and Redis private, bind published APIs to loopback, and prevent workloads from reaching real operators. Keep credentials, state and runtime data out of Git and logs.

## Acceptance criteria

| Operation | Observable pass condition |
|---|---|
| Create | A valid request returns a unique ID and reports running only after health checks pass. Invalid templates and duplicate names return nonzero without creating extra resources. |
| List | A new CLI process shows each live sandbox once with its name, template, status and expiry. No credentials appear. |
| Destroy | Only resources belonging to the selected ID disappear. Repeated deletion leaves unrelated resources unchanged. Failed cleanup remains visible and retryable. |
| Quotas | A request at the configured limit succeeds if capacity is available. The next request exceeding count, CPU or memory fails before provisioning. Verify actual container limits and release reservations after teardown. |
| Expiry | A short-lived sandbox disappears by the next successful scheduled cleanup after its UTC deadline. A longer-lived peer stays healthy. Reject TTL above policy. |

## Two-sandbox demonstration

Use a test policy allowing two basic stacks. Record existing Docker resources before starting. The following commands describe the proposed interface.

```bash
sandboxctl create --name alpha --template basic --ttl 1h
sandboxctl create --name beta --template basic --ttl 1h
sandboxctl list
```

1. Confirm distinct networks, volumes, credentials and Terraform state. Verify each stack reaches its own database and cache. Direct connections between stacks must fail in both directions.
2. In each database, seed subscriber DEMO-001 with 1,000 cents. Add 2,000 cents only in alpha. Read both records again. Expect 3,000 in alpha and 1,000 in beta. Repeat with distinct values under the same Redis key.
3. Run `sandboxctl destroy --name alpha`. Confirm beta still passes health checks and retains its values.
4. Run `sandboxctl destroy --name beta`. Compare with the baseline. No test containers, networks, volumes, active registry entries, reserved ports or quota allocations may remain. Existing unrelated resources must survive.
5. Repeat with a short TTL for alpha and a longer TTL for beta. Allow the scheduler to remove alpha, verify beta, then destroy beta. Record sanitized results and timestamps.

No template edits, manual port changes or manual Docker cleanup are allowed during the demonstration.
