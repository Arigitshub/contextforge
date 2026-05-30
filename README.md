# ContextForge 🧠

A zero-dependency rule-based cognitive heuristics processor. ContextForge parses raw transcripts and dialogue text, automatically isolating somatic indicators, physiological logs, relational conflict markers, and actionable follow-ups for direct integration into your personal Life OS vaults.

## Features
- **Somatic Logs Extractor:** Isolates physiological signals (sleep quality, exhaustion levels, physical ailments).
- **Conflict Tracking:** Flags instances of verbal arguments, relational clashes, or friction.
- **Action Items Parser:** Converts conversational commitments and declarations into clean Markdown checkboxes.
- **Zero-Dependency:** Uses standard regex structures to deliver instant results on local terminals.

## Installation
ContextForge is bundled within the `omniscribe` package. To install it directly from PyPI:
```bash
pip install omniscribe
```

## Quick Start
Parse transcript files directly:
```bash
contextforge input_transcript.txt --output vault_report.md
```
Output the metrics as raw JSON structures for external integrations:
```bash
contextforge input_transcript.txt --json
```

## Programmatic API

```python
from contextforge.core import extract_metrics

text = "I feel really tired today, need to sleep early. Also need to write the docs."
metrics = extract_metrics(text)

print(metrics["somatic_logs"])
# Output: ["I feel really tired today, need to sleep early"]

print(metrics["action_items"])
# Output: ["need to sleep early", "need to write the docs"]
```
