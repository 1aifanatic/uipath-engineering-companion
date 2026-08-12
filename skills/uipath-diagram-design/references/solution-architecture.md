# Solution Architecture

Use for a verified overview of components, services, systems, stores, humans, and data movement.

## Layout

- Use a left-to-right primary flow.
- Group components into at most three zones such as business channels, UiPath platform, and enterprise systems.
- Keep primary-path nodes aligned and equal in visual weight.
- Place exception handling, human review, and evidence below the primary flow.
- Use one focal UiPath integration or service and, when needed, one focal human-review surface.

## UiPath semantics

Name the actual level of abstraction: `Orchestrator queue`, `unattended process`, `Action Center task`, `Integration Service connection`, or `Maestro orchestration`. Avoid a generic `UiPath` box when the owner is known.

Use official output or approved design evidence for every connection. A line means a meaningful relationship, not merely that two products coexist.

## Quality checks

- Text fits comfortably inside every component.
- Zone labels have clear space above the first node.
- Main-flow labels sit above their connectors.
- Secondary paths do not cross the primary line or pass behind nodes.
- The picture remains understandable when icons are removed.

See [the employee-onboarding example](../assets/example-solution-architecture.html).
