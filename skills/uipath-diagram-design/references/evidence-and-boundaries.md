# Evidence and UiPath Boundaries

## Evidence priority

Use the strongest available source for every visual claim:

1. Validated output from an official UiPath skill or observed platform query.
2. Approved repository content, PDD, SDD, ADR, or process document.
3. An explicit user decision made for the current diagram.
4. Working notes whose status is visible.
5. A labeled inference used only to complete a communication draft.

Never turn a proposed component, untested path, or planned deployment into an unlabeled fact.

## Evidence inventory

Before drawing, record for each node or connector:

- Label and semantic role.
- Source or evidence pointer.
- Status: proven, approved, proposed, inferred, or synthetic.
- Confidentiality or redaction need.
- Official UiPath owner when executable work is implied.

Put the overall status in `<metadata>`. Use a visible eyebrow such as `APPROVED DESIGN`, `DRAFT`, `SYNTHETIC EXAMPLE`, or `OBSERVED CURRENT STATE`.

## Official ownership

- `.xaml` and coded workflows: `uipath-rpa`.
- Agents and `agent.json`: `uipath-agents`.
- `.flow`: `uipath-maestro-flow`.
- `.bpmn` and Maestro BPMN projects: `uipath-maestro-bpmn`.
- SDD and `.uipx`: `uipath-solution` or `uipath-planner`.
- Tenant, Orchestrator, admin, and governance state: `uipath-platform`, `uipath-admin`, or `uipath-governance`.
- Product and artifact review: `uipath-review`.

An illustrative process diagram is not a deployable BPMN artifact. A component box is not proof of configuration. A sequence message is not proof that an API call succeeded.

## Public and brand safety

UiPath Boost is an independent community project. Keep that status clear in public examples.

Use product names as text when relevant. Include a UiPath logo only when the user provides an authorized local asset or documented permission that covers the intended use. Do not download, bundle, redraw, or imply permission for the official logo.

Use synthetic or approved redacted data in public diagrams. Exclude tenant names, folder identifiers, credentials, internal endpoints, customer names, and security-sensitive topology unless publication is explicitly authorized.
