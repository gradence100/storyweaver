# storyweaver

**Weave multi-agent log files into a readable narrative timeline.**

When you run a multi-agent system experiment, you end up with a directory full of
markdown logs, observations, and reports. Piece by piece they tell a story, but you
have to read them all to see it.

`storyweaver` scans a directory of markdown files from a multi-agent system,
extracts timestamps, agent references, and key content, then weaves everything into
a single chronological narrative. Output as HTML (for browsing) or Markdown (for
further editing).

## Quick Start

```bash
pip install storyweaver

# Generate an HTML timeline of your experiment logs
storyweaver ./experiment-logs/ --format html -o timeline.html

# Or just print a markdown summary
storyweaver ./observations/ --format md
```

## Features

- **Zero dependencies** — pure Python standard library, no pip installs needed
- **Auto-discovery** — finds all markdown files recursively
- **Timeline sorting** — extracts ISO dates (2026-06-01) and compact dates (20260601)
- **Agent detection** — identifies agent name references (e.g., Lin-xiao, Zhao-xin)
- **Dual output** — HTML (interactive timeline) or Markdown (editable report)
- **Hidden file skip** — ignores .hidden directories by default

## Use Cases

- **Research**: Quickly review what happened in a multi-agent experiment
- **Debugging**: Spot when agents first encountered problems
- **Onboarding**: Give new team members a single-page narrative instead of 50 log files
- **Publication**: Generate a timeline appendix for papers

## How It Works

```
input directory/
  agent-alpha-log.md       -->  scanner extracts: title, date, agent refs, preview
  agent-beta-report.md     -->  scanner extracts: title, date, agent refs, preview
  observations-round1.md   -->  scanner extracts: title, date, agent refs, preview
       |
       v
  narrator weaves into chronological order
       |
       v
  timeline.html or timeline.md
```

## License

MIT
