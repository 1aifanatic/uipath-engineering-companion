# Process Swimlane

Use for responsibility, ownership, and handoffs across business users, UiPath automations, robots, reviewers, and systems of record.

## Layout

- Use horizontal lanes with labels in a fixed left margin.
- Assign every step to exactly one lane.
- Order steps so the dominant flow advances left to right.
- Emphasize the handoff that introduces human review or material coupling.
- Let straight-through and exception branches converge at a clearly owned system step.

## UiPath semantics

Separate a UiPath service from an unattended robot when they perform different work. Use human lanes for accountable decisions, not for passive notification. Use system lanes only for actions the external system owns.

This is an explanatory process view, not executable BPMN. Route BPMN authoring to `uipath-maestro-bpmn`.

## Quality checks

- Every lane has one named owner.
- No step crosses a lane boundary.
- Handoffs cross boundaries cleanly without long backtracking paths.
- Exception labels and arrowheads remain outside node text.
- A reader can identify the system of record and decision owner immediately.

See [the purchase-order example](../assets/example-process-swimlane.html).
