# Deployment and Integration

Use for environment promotion, release controls, runtime compute, managed connections, and enterprise endpoints.

## Layout

- Use three zones when possible: delivery control, UiPath platform, and connected systems.
- Keep Dev, Test, and Production promotion on one horizontal line.
- Put runtime machines, robots, and integration services below the promotion path.
- Use orange for the release gate and Production target.
- Use link blue for external runtime calls and dashed muted lines for configuration bindings.

## UiPath semantics

Separate package promotion from runtime execution. A release arrow means an approved artifact moves between environments; an API arrow means a verified runtime integration. Show folders, tenants, machines, robot pools, or connections only at the level supported by evidence.

Platform mutations remain with `uipath-platform`, `uipath-admin`, or `uipath-governance`. The diagram does not deploy or configure anything.

## Quality checks

- Promotion and runtime flows have visibly different paths.
- Production is not implied before an approval gate.
- External protocols are labeled.
- Cross-cutting bindings do not masquerade as runtime calls.
- No credential, tenant identifier, internal endpoint, or customer-sensitive topology appears in public output.

See [the cloud-deployment example](../assets/example-deployment-integration.html).
