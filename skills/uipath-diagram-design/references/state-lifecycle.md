# State and Lifecycle

Use for finite states and the events, guards, retries, actions, and outcomes that connect them.

## Layout

- Use rounded rectangles for states, a filled dot for start, and a ringed dot for each terminal end.
- Orient the happy path left to right.
- Put recovery or exception states below the happy path.
- Label every transition as `event [guard] / action`, omitting unused parts.
- Use orange for the state or transition the reader must notice, commonly bounded retry.

## UiPath semantics

Name a real lifecycle surface such as a queue transaction, human task, case, job, document review, or deployment approval. Verify product-defined states with the official owner; otherwise label the lifecycle as proposed or synthetic.

## Quality checks

- Every state has a distinct meaning and exit condition.
- Transition count stays below twice the number of states.
- Retry guards are bounded and failure evidence is visible.
- Return paths are distinct from forward paths.
- Terminal success and failure cannot be confused.

See [the queue-recovery example](../assets/example-state-lifecycle.html).
