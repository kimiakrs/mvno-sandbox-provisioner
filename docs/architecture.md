# LAB-03 architecture and capacity

This design targets one trusted Linux developer VM. The first demonstration runs the same basic template twice. All subscriber records are synthetic and all operator responses come from local mocks.

```mermaid
flowchart TD
    Y[Approved YAML template] --> C[Python CLI]
    C <--> R[(SQLite registry)]
    C --> T[Terraform module]
    T --> A[(Alpha state)]
    T --> B[(Beta state)]
    T --> D[Docker Engine]
    D --> X[Alpha private network]
    D --> Z[Beta private network]
    X --> P[Alpha PostgreSQL and volume]
    X --> Q[Alpha Redis]
    Z --> S[Beta PostgreSQL and volume]
    Z --> U[Beta Redis]
```

## Resource ownership

1. The CLI validates the template and reserves a unique name, immutable ID and capacity in one SQLite transaction. The registry tracks status, limits and expiry across CLI invocations.
2. Terraform receives validated variables and a private state directory for that ID. Docker runs the workloads. Label every resource with its sandbox ID and verify readiness before reporting success.
3. List reads the registry. Inspect compares live resources with the expected inventory. If creation fails, keep recovery information until cleanup succeeds.
4. Manual destroy and scheduled expiry share one cleanup path. Verify ownership, destroy only that ID's resources and release the reservation after checking for leftovers. Never run a host-wide prune.

Compose project names can separate simple stacks. Terraform adds a plan and an explicit resource inventory for each independent teardown. This choice adds provider installation and state protection work. Keep secrets and state outside Git with owner-only permissions.

Private networks, independent credentials and distinct volumes prevent accidental sharing. Keep databases and caches unpublished, bind optional APIs to loopback and restrict outbound access. Docker administrators control all stacks on the shared kernel. Mutually untrusted tenants are outside scope.

## Read-only preflight

Run from the developer account on the target VM.

```bash
uname -m
nproc
free -h
df -h /
python3 --version
python3 -m pip --version
git --version
docker version
docker compose version
docker system df
terraform version
gh --version
```

## Initial budget

Observed after cleanup on Ubuntu 22.04 ARM64 with 6 vCPUs, 5.8 GiB total RAM, 3.0 GiB available RAM and 16 GiB free disk. Recheck before provisioning. These are proposed limits, not measured application peaks.

| Workload | CPU per stack | RAM per stack | RAM for two |
| --- | ---: | ---: | ---: |
| PostgreSQL | 0.5 | 256 MiB | 512 MiB |
| Redis | 0.25 | 128 MiB | 256 MiB |
| Basic total | 0.75 | 384 MiB | 768 MiB |
| Optional API and mock combined | 0.25 | 256 MiB | 512 MiB |
| Full total | 1 | 640 MiB | 1280 MiB |

Two basic stacks leave about 2.25 GiB of the observed available RAM. Two full stacks leave about 1.75 GiB for overhead and changes in other workloads. Start with two stacks maximum, a two-hour default lifetime and an eight-hour maximum. Measure disk use before and after pulling images and growing volumes. Revisit limits if readiness fails or the host starts swapping actively.
