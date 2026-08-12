# UiPath Diagram Design

[Back to all skill guides](README.md) · [View the skill source](../../skills/uipath-diagram-design/SKILL.md)

## At a glance

| | |
|---|---|
| **Invocation** | Model-invoked — start it explicitly or let the agent select it when the request fits. |
| **Purpose** | Turn verified UiPath facts into a crisp explanatory diagram. |
| **Use it when** | You need architecture, a swimlane, a sequence, a lifecycle, or deployment/integration topology. |
| **Do not use it for** | Creating executable XAML, Flow, BPMN, agent, or tenant configuration. |
| **Primary output** | Matching diagram-only HTML, SVG, and 1600x900 PNG files. |
| **Maturity** | Pilot |

## What it does

This skill converts approved UiPath design information into a visual that people can understand quickly. It uses one of five focused diagram grammars, keeps UiPath product facts tied to evidence, exports three useful formats, and inspects the rendered PNG before declaring the work complete.

The result is a communication artifact. It explains a design or observed system; it does not deploy, configure, or validate the underlying UiPath solution.

## Before and after

### Before

A team has an SDD, review notes, screenshots, and a list of UiPath products. Someone draws many small boxes, arrows cross labels, text escapes the components, and proposed connections look identical to verified ones. The diagram is difficult to reuse in a README or presentation.

### After

The audience question and evidence status are explicit. One diagram type controls the layout. The visual has a clear reading direction, no more than two focal elements, contained text, traceable connectors, and accessible metadata. The team receives a browser-ready HTML file, scalable SVG, and presentation-ready PNG.

## When to reach for it

Invoke `$uipath-diagram-design` directly, or ask naturally for a UiPath diagram.

| You need to show | Diagram type | Example |
|---|---|---|
| Components, services, systems, and data flow | Solution architecture | [Employee onboarding](../../skills/uipath-diagram-design/assets/example-solution-architecture.png) |
| Owners, steps, and human exception handoffs | Process swimlane | [Purchase-order change](../../skills/uipath-diagram-design/assets/example-process-swimlane.png) |
| Time-ordered calls and responses | Interaction sequence | [Refund review](../../skills/uipath-diagram-design/assets/example-interaction-sequence.png) |
| States, retries, success, and failure | State and lifecycle | [Queue recovery](../../skills/uipath-diagram-design/assets/example-state-lifecycle.png) |
| Environment promotion and external connections | Deployment and integration | [Cloud deployment](../../skills/uipath-diagram-design/assets/example-deployment-integration.png) |

### Use a neighboring skill instead

- Use `uipath-solution` or `uipath-planner` when the SDD or solution design must be authored first.
- Use `uipath-maestro-bpmn` when the required output is executable BPMN.
- Use `uipath-maestro-flow`, `uipath-rpa`, or `uipath-agents` for executable product artifacts.
- Use `uipath-review` when the architecture facts have not yet been verified.
- Use `uipath-solution-storytelling` when the main outcome is an article, presentation narrative, or demo script.

## Prerequisites

You need only three things:

1. What you want the audience to understand.
2. An approved source such as an SDD, repository, review result, process notes, or explicit decisions.
3. A destination folder for the diagram.

If details are intentionally fictional, say that the example is synthetic. The skill will label it clearly.

## What it produces

For a diagram named `employee-onboarding`, the default structure is:

```text
diagrams/employee-onboarding/
|-- employee-onboarding.html
|-- employee-onboarding.svg
`-- employee-onboarding.png
```

- **HTML:** open it directly in any modern browser; it contains the whole diagram.
- **SVG:** use it in documentation and tools that need scalable vector artwork.
- **PNG:** use it in GitHub READMEs, articles, presentations, and videos.

Existing files are protected. A new versioned name is used instead of silently overwriting the previous diagram.

## How it works

### The simplest way

1. Install the full UiPath Boost catalog once.
2. Paste one of the prompts below and attach or name your source documents.
3. Review the PNG; request content changes in plain language.

The agent then:

1. Selects one of the five diagram types.
2. Lists the verified, proposed, inferred, or synthetic facts.
3. Designs within the node and connector budget.
4. Creates a self-contained 1600x900 HTML diagram.
5. Exports SVG and PNG using the bundled helper.
6. Opens the PNG and corrects clipping, collisions, and ambiguous arrows.

## Example prompt

```text
Use $uipath-diagram-design.

Create a solution architecture from the approved SDD in this repository.
The audience is the automation support team.
Show the business input, UiPath services, queues, robots, human-review path,
external systems, and operational evidence.

Use only verified facts. Label any inference. Save HTML, SVG, and PNG under
diagrams/support-architecture and inspect the PNG before finishing.
```

Short prompts work too:

```text
Create a UiPath swimlane from these process notes and highlight the human exception handoff.
```

```text
Show this queue transaction's retry and failure lifecycle as a UiPath diagram.
```

```text
Create a deployment diagram showing GitHub, Dev, Test, Production, robots, and SAP integration.
```

## Common questions

**Do I need to choose the diagram type myself?**

No. Describe what the reader must understand. The skill selects the smallest suitable grammar and tells you which one it used.

**Does it create executable UiPath workflows?**

No. The output explains verified product artifacts. Official UiPath skills remain responsible for authoring and validation.

**Can I use the diagrams in a README or presentation?**

Yes. Use PNG for easy sharing, SVG for scalable artwork, and HTML for the highest-fidelity browser view.

**What happens if Chrome or Edge is unavailable?**

HTML and SVG can still be produced. PNG remains incomplete, and the agent must report the missing browser rather than claiming success.

**Will it include the official UiPath logo?**

Only when you supply an authorized local asset or documented permission covering that use. The default visual system uses product names and UiPath-oriented semantics without bundling the official logo.

## It's working if

- The diagram answers one clear audience question.
- Every node and connection is proven, approved, inferred, or synthetic.
- The selected grammar matches the information relationship.
- Text stays inside boxes and never touches connectors.
- Off-axis paths are orthogonal and independently traceable.
- Orange identifies no more than two focal elements.
- HTML works offline, SVG parses, and PNG is exactly the requested size.
- The final response links every file and identifies the next official UiPath owner.

## Where it fits

This is a **model-invoked communication discipline** in UiPath Boost. It can visualize approved outputs from discovery, solution design, review, observability, security assessment, release readiness, and storytelling workflows. Use [UiPath Project Router](uipath-project-router.md) when the larger route is unclear.

## Official UiPath handoff

Use the owning official skill after the diagram reveals required product work:

- `uipath-rpa` for XAML and coded workflows.
- `uipath-agents` for agents.
- `uipath-maestro-flow` or `uipath-maestro-bpmn` for executable orchestration.
- `uipath-solution` for solution design artifacts.
- `uipath-platform`, `uipath-admin`, or `uipath-governance` for tenant and platform changes.

The diagram does not authorize those changes.

## Related resources

- [Skill source](../../skills/uipath-diagram-design/SKILL.md)
- [Visual system](../../skills/uipath-diagram-design/references/visual-system.md)
- [Evidence and ownership rules](../../skills/uipath-diagram-design/references/evidence-and-boundaries.md)
- [Export instructions](../../skills/uipath-diagram-design/references/export.md)
- [Exporter helper](../../skills/uipath-diagram-design/scripts/export_diagram.py)
- [HTML architecture example](../../skills/uipath-diagram-design/assets/example-solution-architecture.html)
- [HTML swimlane example](../../skills/uipath-diagram-design/assets/example-process-swimlane.html)
- [HTML sequence example](../../skills/uipath-diagram-design/assets/example-interaction-sequence.html)
- [HTML lifecycle example](../../skills/uipath-diagram-design/assets/example-state-lifecycle.html)
- [HTML deployment example](../../skills/uipath-diagram-design/assets/example-deployment-integration.html)
- [Third-party notices](../../THIRD_PARTY_LICENSES.md)
