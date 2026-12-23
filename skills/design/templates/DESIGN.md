---
version: alpha
name: "<Project name>"
description: "<One line: what it is, who it is for, what it should feel like>"
colors:
  primary: "<#hex>"
  surface: "<#hex>"
  text: "<#hex>"
typography:
  heading:
    fontFamily: "<Heading face>"
    fontSize: "<32px>"
  body:
    fontFamily: "<Body face>"
    fontSize: "<16px>"
rounded:
  md: "<8px>"
spacing:
  group: "<24px>"
  section: "<64px>"
motion:                      # delete if nothing moves
  state-change:
    duration: "<100ms>"
    timingFunction: "<ease-out>"
---

# <Project name> design rules

<!--
How to use this file. Delete this comment when you are done.
- Keep it short and true. Only write what is in the code or what the owner said.
- Mark each entry "in use" (found in the code) or "decided" (the owner said so), with a date for
  decisions. Never write a guess as decided.
- The token config in code is what ships. If this file and the code disagree, fix one of them.
- Delete any section you have nothing real to put in. An empty section is worse than a missing one.
- To make every UI change go through an independent review, add a line reading
  "Design review: strict" under Overview. Leave it out and reviews stay light.
-->

Token source of truth: `<path to the theme config, CSS variables or tokens file>`

## Overview

<Two or three sentences. Who this is for. What a visitor should feel in the first few seconds.
What it must never be mistaken for.>

## Colors

| Role | Token | Value | Use | Status |
|---|---|---|---|---|
| Primary | `<token>` | `<#hex>` | <where it is used, and how sparingly> | <in use / decided YYYY-MM-DD> |
| Surface | `<token>` | `<#hex>` | <the main ground> | |
| Text | `<token>` | `<#hex>` | | |

<If a color carries meaning (a status, a tier, a content type), write the mapping here. A color
that means something in one place means it everywhere.>

## Typography

| Use | Class or token | Size | Status |
|---|---|---|---|
| Page title | `<class>` | <40px> | |
| Section heading | `<class>` | <30px> | |
| Body | `<class>` | <16px> | |
| Small print | `<class>` | <14px> | |

<Name the sizes that are off-limits if the framework offers others, so a stray one is recognizable
as drift.>

## Layout

<The spacing steps in use, section padding, the container width, and which breakpoints matter.>

## Elevation & Depth

<How surfaces get depth here: flat with lines, shadow, layered color, imagery. Name the card recipe
and the section background treatment exactly. Name anything that is not allowed.>

## Shapes

<Which corner radius goes on which kind of element.>

## Motion & Micro-interaction

<What moves, how fast, and what deliberately stays still. What happens under reduced motion.>

## Voice & Content Strategy

<How the interface talks: sentence or title case, the product's own names for things and the words
it does not use, how buttons are worded, how dates and numbers are written.>

## Components

Reuse these. Do not rebuild them.

| Component | Path | Use it for |
|---|---|---|
| <Name> | `<path>` | <what it is for> |

## Do's and Don'ts

Rules the owner stated, in their words:

- <"...">  (decided YYYY-MM-DD)

Rejected designs. Each entry is one thing that was built and sent back. An entry bans what the
owner said it bans, not every technique the design happened to use.

- **YYYY-MM-DD, <page or section>.** Built: <what it was>. Owner: "<their words>". Replaced with:
  <what took its place>.

## Open questions

<Inconsistencies found in the code, and choices nobody has made yet.>
