![Cloudflare Pages](https://img.shields.io/badge/-Cloudflare%20Pages-black?style=flat&logo=cloudflare&logoColor=F6821F)
![MDX](https://img.shields.io/badge/-MDX-black?style=flat&logo=mdx&logoColor=white)
![Markdown](https://img.shields.io/badge/-Markdown-black?style=flat&logo=markdown&logoColor=ffffff)

# Cindor Docs

> Documentation, roadmaps, and learning guides for backend, system design, and Go.

> [!NOTE]
> Cindor Docs is actively under development, and the content is
> a work in progress. In addition to the learning material itself, the
> site tracks the curriculum as it evolves, with changelogs.
>
> **NOTE**: All content on this documentation site is subject to change,
> and as new guides and roadmaps can added or reworked, the information on
> this site may change.

## About Cindor Docs

Cindor Docs is a knowledge base built for people learning backend
engineering, system design, and Go. Every guide and roadmap 
on this site exists to help learners go from fundamentals to
production-grade understanding. The work is organized around
a simple belief:

> **Clear, practical documentation makes hard topics learnable.**

The content within this repository spans around three areas with plans
to add more. 
 - For backend engineering, we document core concepts that
we learned from [Sriniously (YouTube)](https://www.youtube.com/@sriniously)
and other channels found in our global [RESOURCE.md](RESOURCE.md).
 - For system design, we find and document roadmaps with working examples on 
concepts that break down complex system design theory in understandable
bite-sized guides; This can be found in our global [RESOURCE.md](RESOURCE.md)
file. 
 - For Go, we write guides centered on the language itself, its standard
library, and working code that follows idiomatic best practices.

We are a small team that cares about accuracy and clarity. We ship content
through our own review and publishing process, and we keep the material
current as the topics evolve.

## What Is This Site?

Cindor Docs is a documentation site that serves as the home for our
learning material. While the main website acts as the storefront and
portfolio, this is where the guides live and where we work in the open with
changelogs, ideas, and anything else we need to document. Here you will
likely find the following:

- **Learning Guides**: step-by-step documentation for backend concepts,
  system design, and Go.
- **Roadmaps**: structured paths that show what to learn, in what order,
  and why each step matters.
- **Changelogs**: detailed release notes for the content on this site as
  it evolves.

This site is more than just a collection of documentation. It is a living
document that we use to track the curriculum, share our ideas, and document
the journey of learning these topics with the people who use this site.

## Documentation Guide

All documentation lives under a root `vault/` directory. Most of us use 
[Obsidian](https://obsidian.md/) to write and organize our documentation. 
Alongside this, we keep a folder structure organized per topic,
whether it is a backend concept, a system design pattern, or a Go guide.

Provided below is our recommended folder structure to follow:

```bash
vault/
├── index.md                  # Documentation landing page (root index.md)
├── backend/<topic>/          # One folder per topic, organized by slug
│   ├── index.md              # Overview and details for the specific topic
│   └── changelogs/           # Per-topic changelogs organized by date and shortform
│       └── YYYY-MM-DD-changelog-<shortform>.md
├── system-design/<topic>/    # One folder per topic, organized by slug
│   ├── index.md              # Overview and details for the specific topic
│   └── changelogs/           # Per-topic changelogs organized by date and shortform
│       └── YYYY-MM-DD-changelog-<shortform>.md
├── go/<topic>/               # One folder per topic, organized by slug
│   ├── index.md              # Overview and details for the specific topic
│   └── changelogs/           # Per-topic changelogs organized by date and shortform
│       └── YYYY-MM-DD-changelog-<shortform>.md
└── */                        # Any other topic or subcategory organization after backend, system-design, go
    └── ...
```

| Section | Description |
| --- | --- |
| [Home](vault/index.md) | Documentation landing page, and root index.md file for the vault. |
| [Backend](vault/backend/) | One folder per topic with its own docs and changelog subfolder. |
| [System Design](vault/system-design/) | One folder per topic with its own docs and changelog subfolder. |
| [Go](vault/go/) | One folder per topic with its own docs and changelog subfolder. |

## Changelogs & Updates Structure

Every topic has its own `changelog/` folder, each containing a dated changelog file following the pattern:

- `YYYY-MM-DD-changelog-<shortform>.md`

```bash
backend/http/changelog/
└── [2026-08-11]-changelog-[http-guides].md
```

Each changelog file has the same pattern, following
the [changelog template](tmpl/changelog-note.md) that is
used as a starting point.
