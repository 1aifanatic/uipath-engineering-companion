# UiPath Diagram Visual System

Use this reference for every diagram. It defines the stable communication grammar; the selected type reference defines layout.

## Canvas and tokens

| Role | Value | Use |
|---|---|---|
| Canvas | `#FFFFFF` | Page and label masks |
| Secondary | `#F7F8FA` | Alternating lanes and quiet zones |
| Ink | `#172033` | Primary text and component borders |
| Muted | `#667085` | Secondary text and default connectors |
| Hairline | `#D0D5DD` | Dividers and boundaries |
| Accent | `#E85D2A` | One or two focal elements |
| Accent tint | `#FFF1EB` | Focal-node fill |
| Link blue | `#356AA0` | External calls and API connections |
| Success | `#2F7D5B` | Verified outcome or evidence state |

Use system fonts only: `system-ui`, `Segoe UI`, Arial, and a system monospace stack. Use sans-serif for names and monospace for tags, protocols, events, and technical sublabels.

## Semantic node roles

| Role | Treatment |
|---|---|
| Human | Quiet or dashed border, person icon optional |
| Automation | White fill, ink border |
| Orchestration | White fill, ink border; name the verified owner |
| UiPath service | Focal tint only when it is central; otherwise standard node |
| External system | Dashed muted border |
| Data or artifact | Standard node; cylinder icon optional |
| Control or evidence | Green or dashed border when evidence is the message |

Shapes supplement labels; they never replace them. Product names do not prove a product connection exists.

## Complexity budget

- Maximum 9 nodes.
- Maximum 12 connectors.
- Maximum 2 orange focal elements.
- Maximum 5 lanes or lifelines.
- Maximum 3 large zones.
- Target visual density: 4 out of 10.

Split an overloaded visual into overview and detail diagrams.

## Connector rules

1. Draw connectors before nodes so node fills mask line endings.
2. Use straight lines only when endpoints share an x or y coordinate.
3. Route off-axis connections with rounded orthogonal elbows; use no diagonal connectors.
4. Give every arrow label an opaque canvas-colored mask and 6-10 pixels of visible separation from the stroke.
5. Fan multiple connectors along a node edge with at least 12 pixels between attach points.
6. Keep connectors independently traceable. Offset parallel routes and bridge an unavoidable crossing on the less important path.
7. Route around non-endpoint nodes. A connector must not disappear behind an unrelated box.
8. Use dashed lines for returns, optional paths, passive evidence, or bindings; state the meaning in nearby text.

## Diagram-only HTML contract

- Use one inline `<svg viewBox="0 0 1600 900">`.
- Include `<title>`, `<desc>`, and `<metadata>` for accessibility and evidence status.
- Use inline CSS and SVG only.
- Use no JavaScript, external fonts, linked images, gradients, shadows, glows, or decorative application chrome.
- Keep the background opaque white so PNG output matches the HTML and SVG.
- Mark synthetic, inferred, draft, and non-executable content in metadata and a small eyebrow.

## Render review

Inspect the PNG at 100 percent and confirm:

- Every label is inside its intended box or label mask.
- No connector touches text.
- Arrow direction is unambiguous.
- Focal orange has one clear meaning.
- The title and eyebrow are fully visible.
- Zone and lane labels remain readable at presentation size.
- The diagram works without a legend; add a bottom legend only when shapes have non-obvious semantics.
