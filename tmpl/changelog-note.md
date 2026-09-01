---
title: <% tp.system.prompt("What is the Title of this Note?") %>
date: <% tp.file.creation_date("dddd Do MMMM YYYY HH:mm:ss") %>
modified_date: <% tp.file.last_modified_date("dddd Do MMMM YYYY HH:mm:ss") %>
summary: <% tp.system.prompt("Provide a Summary of the Note (Optional)") %>
uuid:
tags:
index_depth:
is_index?: false
hide:
    - navigation
    - toc
---

# [version] - [date]

## Summary

This changelog, dated [date], covers the changes in version [version] of [project]. 
It provides a structured reference for changes, updates, and fixes that were made
in this version [version]. Review the following links for more details:

- [Release Notes](https://github.com/[github-repo]/releases/tag/[version])
- [Docs](https://docs.*.*/releases/tag/version)

### Key Points

Provided below are the key points that are covered in this changelog:
- [ ] Add some brief jotnote key point here.
- [ ] Add some brief jotnote key point here.
- [ ] Add some brief jotnote key point here.


### Added

[Add brief description of what was added, alongside jotnotes below for additional context.]

### Changed/Refactored

[Add brief description of what was changed/refactored, alongside jotnotes below for additional context.]

#### Fixed

[Add brief description of what was fixed, alongside jotnotes below for additional context.]

### Builds

[Optional, add any related builds or artifacts for this release.]
