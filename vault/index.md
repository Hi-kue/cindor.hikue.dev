---
robots: noindex, nofollow
title: Cindor Docs Home
date: Tuesday 1st September 2026 00:00:00
modified_date: Tuesday 1st September 2026 00:00:00
description: Documentation vault for Cindor Docs backend, system design, and Go learning material.
status: new
is_index?: true
tags:
  - index
  - cindor
  - cindor-docs
---

![Cindor Docs Logo](./core/assets/images/cindor-pixel.png)

> [!NOTE]
>   This documentation site is a work in progress. Content here may change as we ship
>   updates, rework guides, or reorganize how we present things. If
>   something is missing, it is probably because we have not shipped it
>   yet or have not gotten around to writing up documentation for it. Please
>   check back later, or keep an eye on the changelogs!

# Cindor Docs

Welcome to the official documentation vault for Cindor Docs! This is where we keep everything we 
write about backend engineering, system design, and Go. Cindor Docs is a knowledge base built for
people learning these topics, from fundamentals all the way to production-grade understanding.

We document three areas with plans to add more: 
 - For backend engineering, we document core concepts
   that we mostly learned from channels such as [Sriniously (YouTube)](https://www.youtube.com/@sriniously)
   and other sources found in our global [RESOURCE.md](../RESOURCE.md). 
 - For system design, we find and document roadmaps with working examples that break down complex system design theory into understandable, bite-sized guides. 
 - For Go, we write guides centered on the language itself, its standard library, and working
   code that follows idiomatic best practices.

With that said, if you are looking for release notes, setup guides, learning roadmaps or anything else
we have documented it will live here.

---

## What Lives Here?

For the most part, we plan to only have a couple of folders for the most important things we plan to document.
Here are the root folders that will exist no matter what we work on in the future and document:

- **Backend (`/backend`):** 
	- One or multiple folders per topic. Each folder will have overviews, learning guides, and their own
	  changelog folder.
- **System Design (`/system-design`):** 
	- One or multiple folders per topic. Each folder will have roadmaps, worked examples, and their own
	  changelog folder.
- **Go (`/go`):**
	- One or multiple folders per topic. Each folder will have language guides, patterns, and their own
	  changelog folder.

As we continue to develop our learning material, you may notice that active work on certain topics occasionally
slows down or pauses. When a topic has been deprioritized or retired, we will update its changelog and keep the content
available for reference. While we strive to drive every topic toward a solid state, the reality of development
requires us to manage our resources carefully.

Not every topic will reach the finish line, as we have to focus our time and resources on guides that we believe
have the most impact. We appreciate your understanding and deeply apologize for any inconvenience this may cause.

---

## Folder Structure

Every topic will get its own folder, and every topic folder follows mostly the same layout provided below:

```bash
vault/
├── index.md                    # You are here!
├── changelog.md                # Changelog index file for all topics
├── backend/
│   └── <topic>/
│       ├── index.md            # Topic overview/details, root
│       └── changelogs/
│           └── YYYY-MM-DD-changelog-<shortform>.md
├── system-design/
│   └── <topic>/
│       ├── index.md            # Topic overview/details, root
│       └── changelogs/
│           └── YYYY-MM-DD-changelog-<shortform>.md
├── go/
│   └── <topic>/
│       ├── index.md            # Topic overview/details, root
│       └── changelogs/
│           └── YYYY-MM-DD-changelog-<shortform>.md
└── */...
```

A few things to note about this structure:

- **`<topic>`** is a short, url-safe name for the subject (e.g. `http`,
  `databases`).
- **`<shortform>`** is an even shorter label used in changelog filenames to
  describe the update (e.g. `http-guides`, `design-roadmap`).
- **Dates** in changelog filenames use `YYYY-MM-DD` format so they sort
  chronologically in any file listing.
- The `*/...` wildcard at the bottom means we are not limited to backend,
  system design, and Go. Anything else we want to document (internal tooling,
  research, reference material) can slot in at the same level.

This helps us to keep things relatively predictable and makes sure to avoid confusion behind a topic
we are actively working on.

---

## Changelogs

Every topic will have a `changelogs/` folder. Each time we ship an update or publish a new guide, we
add a new file with the following convention below:

```bash
YYYY-MM-DD-changelog-<shortform>.md
```

For example, a new set of HTTP guides that we shipped on August 11th 2026 would be something like this:

```bash
backend/http/changelogs/2026-08-11-changelog-http-guides.md
```

Each changelog file follows the same format. We track what was added, changed, and fixed, and we link to
the source material for that specific update. Additionally, a template is available within the codebase
for our documentation but will not be found here. If you would like to know more about the template,
please consider sending us an email at:

[hello@cindor.dev](mailto:hello@cindor.dev)

The [Changelogs Index](changelog.md) file pulls together the latest version from every topic we have
worked on so you are able to see the state of everything at a glance without digging through subfolders
to find something you are looking for.

---

## How We Write Docs

We use [Obsidian](https://obsidian.md/) to write and organize all of our documentation. Every file is
plain Markdown with optional YAML frontmatter for metadata. Most frontmatter fields aren't optional as
Zensical (our documentation tool of choice) requires specific frontmatter to show on our deployed site
such as the title, description, status, etc.

When adding a new topic, simply follow the steps below:

1. Create the folder under `backend/<topic>/`, `system-design/<topic>/`, `go/<topic>/` or whichever folder you prefer.
2. Add an `index.md` with the topic overview.
3. Add a `changelogs/` folder for release notes.
4. Use the changelog template for your first entry.

---

## QuickLinks

[Resources :lucide-folder-open:](https://codeberg.org/Cindor/cindor-docs/src/branch/main/RESOURCE.md){ .md-button .md-button--primary }
[Changelog :lucide-clipboard-list:](changelog.md){ .md-button .md-button--primary }
[Backend :lucide-server:](backend/){ .md-button .md-button--primary }
[System Design :lucide-layers:](system-design/){ .md-button .md-button--primary }
[Golang :lucide-square-function:](languages/go/){ .md-button .md-button--primary }
[C :lucide-cpu:](languages/c/){ .md-button .md-button--primary }
