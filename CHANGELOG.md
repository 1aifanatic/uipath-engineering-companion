# Changelog

## 0.3.0 - 2026-08-12

### Added

- Added `uipath-diagram-design`, a model-invoked skill for five
  communication-grade UiPath diagram types: solution architecture, process
  swimlane, interaction sequence, state and lifecycle, and deployment and
  integration.
- Added synchronized HTML, SVG, and 1600x900 PNG examples for all five types.
- Added a standard-library Python exporter that extracts inline SVG and uses an
  already installed Chrome, Edge, or Chromium browser for PNG rendering.
- Added a simple three-step README quick start and a detailed skill guide with
  example prompts, before-and-after guidance, output selection, and official
  UiPath handoffs.
- Added third-party attribution and the retained MIT notice for Kathryn
  Lavery's `diagram-design` project.

### Changed

- Increased the catalog to 35 skills: 15 user-invoked and 20 model-invoked.
- Updated package and plugin metadata to version 0.3.0.

## 0.2.0 - 2026-08-05

### Changed

- Classified all 34 skills as user-invoked or model-invoked, enforced the split
  through Codex metadata, and added cross-agent explicit-use descriptions.
- Refreshed official UiPath ownership against the current catalog, including
  `uipath-process-mining`.
- Updated routing, discovery, handoff, wayfinding, prototyping, architecture,
  runbook, task-refinement, knowledge, source-control, and skill-authoring
  behavior.
- Reorganized every human-facing guide around invocation, before-and-after
  scenarios, common questions, observable success, and official handoffs.
- Added behavioral contracts and validation for triggers, non-triggers, safety,
  and completion.
- Added Codex and Claude Code plugin manifests.
- Updated the bundled `skills` CLI dependency to 1.5.22.
- Updated the validation workflow to the Node 24-based GitHub Actions v6 runtimes.

### Removed

- Removed duplicated official UiPath catalog snapshots from individual skills;
  the Project Router now owns the catalog snapshot.

### Attribution

- Added an acknowledgment of the engineering-skill patterns that inspired the
  UiPath-specific adaptations.
