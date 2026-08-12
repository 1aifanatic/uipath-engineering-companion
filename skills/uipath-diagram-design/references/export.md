# Export HTML to SVG and PNG

Use the bundled helper after the HTML has been created and reviewed for structural completeness.

## Basic command

```bash
python scripts/export_diagram.py diagrams/my-diagram/my-diagram.html --svg --png
```

The helper writes files beside the HTML by default:

```text
diagrams/my-diagram/
|-- my-diagram.html
|-- my-diagram.svg
`-- my-diagram.png
```

Use `--output-dir PATH` to choose another directory. Existing outputs are protected; add `--force` only after confirming replacement is intended. Prefer a versioned diagram slug over forced replacement.

## Browser selection

SVG extraction uses only Python's standard library. PNG export requires an already installed Chrome, Edge, or Chromium browser. The helper checks common executable names and Windows installation paths.

Provide a browser explicitly when detection is ambiguous:

```bash
python scripts/export_diagram.py diagram.html --png --browser "C:\Program Files\Google\Chrome\Application\chrome.exe"
```

The helper never downloads or installs a browser. If no compatible browser is available, keep the valid HTML and SVG, report PNG as incomplete, and give the user the exact error.

## Size and inspection

The standard output is 1600x900. Change it only when the user requests another aspect ratio:

```bash
python scripts/export_diagram.py diagram.html --svg --png --width 1920 --height 1080
```

Open the PNG after export and inspect the actual rendered pixels. Successful process exit and file creation do not prove visual quality.
