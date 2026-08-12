# Interaction Sequence

Use for time-ordered calls, returns, approvals, events, and notifications among at most five participants.

## Layout

- Place participant boxes in one horizontal row.
- Draw dashed vertical lifelines and narrow activation bars.
- Let time move from top to bottom; no message arrow points upward.
- Use solid blue for calls, dashed muted lines for returns, and orange for one or two headline outcomes.
- Use a framed `ALT`, `OPT`, or `LOOP` region only when a branch is essential to the communication question.

## UiPath semantics

Distinguish Maestro orchestration, agent reasoning, unattended automation, human decisions, and external APIs. A human approval is a message with a decision owner; it is not an autonomous agent result.

Keep the diagram explanatory. Route `.flow`, BPMN, agent, API workflow, and task authoring to their official owners.

## Quality checks

- Maximum five participants and twelve messages.
- Return messages are dashed and use filled arrowheads.
- Labels occupy the open space above their message lines.
- Activation bars start and end around the work they represent.
- Long messages do not collide with intermediate lifelines.

See [the refund-review example](../assets/example-interaction-sequence.html).
