---
description: Information architecture patterns, sitemap notation, card sorting and tree testing, with templates for writing an IA down.
---

# Information Architecture Patterns

Depth for this skill's structure work (`../../structure.md`): IA structures, sitemaps, card sorting,
and validation methods. Open it when a site map or navigation decision is bigger than the short
rules in [structure.md](../../structure.md). The numbers below (depth, breadth, participant counts,
targets) are common rules of thumb, not laws: a project's own research or conventions replace them.

---

## IA Structure Types

### Pattern Comparison

| Pattern | Description | Best For | Example |
|---------|-------------|----------|---------|
| **Hierarchical** | Tree structure, parent-child | Content-heavy sites, documentation | Wikipedia, docs sites |
| **Sequential** | Linear progression | Onboarding, wizards, tutorials | Checkout, signup |
| **Matrix** | Multiple categorizations | Faceted search, product catalogs | E-commerce, job boards |
| **Hub-and-spoke** | Central hub with radiating spokes | Dashboards, portals | App home screens |
| **Database** | Dynamic content assembly | Search-driven experiences | Search engines, feeds |

---

## Hierarchical Architecture

### When to Use
- Users need to browse and discover
- Content has natural categories
- Navigation follows a clear path

### Structure Pattern

```
Home
├── Level 1 Category
│   ├── Level 2 Subcategory
│   │   ├── Level 3 Item
│   │   └── Level 3 Item
│   └── Level 2 Subcategory
│       └── Level 3 Item
└── Level 1 Category
    └── Level 2 Subcategory
```

### Guidelines

| Guideline | Recommendation |
|-----------|----------------|
| Depth | 3-4 levels maximum |
| Breadth | 5-9 items per level (7±2) |
| Labels | User language, not internal jargon |
| Overlap | Minimize—items should live in one place |

### Example: Documentation Site

```
Documentation
├── Getting Started
│   ├── Installation
│   ├── Quick Start
│   └── Configuration
├── Guides
│   ├── Authentication
│   ├── Data Management
│   └── Deployment
├── API Reference
│   ├── Endpoints
│   ├── Data Types
│   └── Error Codes
└── Resources
    ├── Examples
    ├── Changelog
    └── FAQ
```

---

## Sequential Architecture

### When to Use
- Task has a defined order
- Steps depend on previous steps
- Completion is the goal

### Structure Pattern

```
Step 1 ──▶ Step 2 ──▶ Step 3 ──▶ Completion
  │          │          │
  ▼          ▼          ▼
(Save)    (Save)     (Save)
```

### Guidelines

| Guideline | Recommendation |
|-----------|----------------|
| Length | 3-7 steps (break up longer flows) |
| Progress | Always show progress indicator |
| Navigation | Allow back but validate forward |
| Exit | Save progress, allow resume |

### Example: Onboarding Flow

```
Step 1: Account Creation
    │
    ▼
Step 2: Profile Setup
    │
    ▼
Step 3: Preferences
    │
    ▼
Step 4: Team Invitation
    │
    ▼
Step 5: First Action
    │
    ▼
   Done
```

---

## Matrix Architecture

### When to Use
- Content has multiple attributes
- Users want to filter/sort
- Discovery through facets

### Structure Pattern

```
                 Category A  Category B  Category C
              ┌────────────┬───────────┬───────────┐
Attribute 1   │    Item    │   Item    │   Item    │
              ├────────────┼───────────┼───────────┤
Attribute 2   │    Item    │   Item    │   Item    │
              ├────────────┼───────────┼───────────┤
Attribute 3   │    Item    │   Item    │   Item    │
              └────────────┴───────────┴───────────┘
```

### Guidelines

| Guideline | Recommendation |
|-----------|----------------|
| Primary facets | 3-5 most important filters |
| Filter display | Show counts, highlight selections |
| Empty states | Handle gracefully when no matches |
| URL structure | Reflect filter state (shareable) |

### Example: Product Catalog

```
Products
├── Filter: Category
│   ├── Clothing
│   ├── Electronics
│   └── Home
├── Filter: Price
│   ├── Under $50
│   ├── $50-$100
│   └── $100+
├── Filter: Rating
│   ├── 4+ stars
│   └── 3+ stars
└── Sort By
    ├── Relevance
    ├── Price: Low to High
    ├── Price: High to Low
    └── Rating
```

---

## Hub-and-Spoke Architecture

### When to Use
- Central point for multiple features
- Users complete tasks, then return
- Features are independent

### Structure Pattern

```
            ┌─────────┐
            │ Feature │
            │    A    │
            └────┬────┘
                 │
┌─────────┐      │      ┌─────────┐
│ Feature │◀────┬┴─────▶│ Feature │
│    D    │     │       │    B    │
└─────────┘     │       └─────────┘
                │
           ┌────┴────┐
           │   HUB   │
           │ (Home)  │
           └────┬────┘
                │
            ┌───┴───┐
            │Feature│
            │   C   │
            └───────┘
```

### Guidelines

| Guideline | Recommendation |
|-----------|----------------|
| Hub content | Overview, quick actions, status |
| Return path | Always visible, one-click |
| Feature depth | Keep spokes shallow (2-3 levels) |
| Cross-links | Minimize spoke-to-spoke navigation |

### Example: Dashboard App

```
Dashboard (Hub)
├── Analytics (Spoke A)
│   ├── Traffic
│   └── Conversions
├── Content (Spoke B)
│   ├── Posts
│   └── Pages
├── Users (Spoke C)
│   ├── Subscribers
│   └── Team
└── Settings (Spoke D)
    ├── General
    └── Integrations
```

---

## Sitemap Notation

### Standard Format

```
Home (/)
├── Products (/products)
│   ├── Category A (/products/category-a)
│   │   ├── Product 1 (/products/category-a/product-1)
│   │   └── Product 2 (/products/category-a/product-2)
│   └── Category B (/products/category-b)
│       └── Product 3 (/products/category-b/product-3)
├── About (/about)
│   ├── Team (/about/team)
│   └── Contact (/about/contact)
└── Resources (/resources)
    ├── Blog (/blog)
    │   └── [Post] (/blog/[slug])
    └── Documentation (/docs)
        └── [Article] (/docs/[slug])
```

### Notation Conventions

| Symbol | Meaning | Example |
|--------|---------|---------|
| `/path` | URL path | `/products` |
| `[dynamic]` | Dynamic route | `/blog/[slug]` |
| `(utility)` | Utility page | `(404)`, `(search)` |
| `*external*` | External link | `*docs.example.com*` |
| `→redirect` | Redirect | `→/new-path` |

### Sitemap Template

```markdown
## Sitemap: [Project Name]

**Version:** [Date]
**Author:** [Name]

### Primary Navigation

Home (/)
├── [Section 1] (/section-1)
│   └── [Page] (/section-1/page)
└── [Section 2] (/section-2)

### Secondary Navigation

Footer Links
├── Privacy (/privacy)
├── Terms (/terms)
└── Contact (/contact)

### Utility Pages

(404) - Not Found
(500) - Server Error
(search) - Search Results

### Notes

- [Any important IA decisions]
- [Content migration notes]
```

---

## Card Sorting Methods

### Method Comparison

| Type | Description | When to Use | Participants |
|------|-------------|-------------|--------------|
| **Open** | Users create own categories | New IA, discovery phase | 15-30 |
| **Closed** | Predefined categories | Validating existing IA | 15-30 |
| **Hybrid** | Some predefined + create own | Partial IA, filling gaps | 15-30 |

### Open Card Sort Process

1. **Prepare cards** - One item per card (30-60 items typical)
2. **Recruit participants** - Match target user profile
3. **Sort session** - Users group into categories they create
4. **Name categories** - Users label their groups
5. **Analyze results** - Identify common groupings

### Closed Card Sort Process

1. **Define categories** - Create target structure (5-10 categories)
2. **Prepare cards** - Same as open sort
3. **Sort session** - Users place cards in predefined categories
4. **Measure agreement** - Calculate category fit scores
5. **Identify problems** - Find items with low agreement

### Analysis Techniques

| Technique | What It Shows |
|-----------|---------------|
| Similarity matrix | How often items were grouped together |
| Dendrogram | Hierarchical clustering of items |
| Category completeness | Items that fit well vs. outliers |
| Standardization grid | Common naming patterns |

### Card Sort Output Template

```markdown
## Card Sort Results: [Project]

**Method:** Open / Closed / Hybrid
**Participants:** [N]
**Cards:** [N]
**Date:** [Date]

### Recommended Categories

| Category | Cards | Confidence |
|----------|-------|------------|
| [Name] | [N] | High/Medium/Low |

### Problem Items

| Item | Issue | Recommendation |
|------|-------|----------------|
| [Card] | Low agreement | [Action] |

### Key Insights

1. [Insight about mental model]
2. [Insight about terminology]
3. [Unexpected grouping]
```

---

## Tree Testing

### What Tree Testing Validates
- Can users find content in proposed IA?
- Where do users get lost?
- Which labels are confusing?

### Process

1. **Create tree** - Text-only representation of IA (no design)
2. **Write tasks** - "Where would you find X?" (15-20 tasks)
3. **Recruit participants** - 50+ for statistical significance
4. **Run test** - Users navigate tree to find answers
5. **Analyze results** - Success rate, directness, time

### Metrics

| Metric | Description | Target |
|--------|-------------|--------|
| **Success rate** | Found correct answer | >80% |
| **Directness** | Found without backtracking | >70% |
| **Time to complete** | Seconds per task | <60s |
| **First click success** | Correct first choice | >50% |

### Tree Test Output Template

```markdown
## Tree Test Results: [Project]

**Participants:** [N]
**Tasks:** [N]
**Date:** [Date]

### Overall Scores

| Metric | Score | Target | Status |
|--------|-------|--------|--------|
| Success | [%] | 80% | ✅/⚠️/❌ |
| Directness | [%] | 70% | ✅/⚠️/❌ |

### Task-Level Results

| Task | Success | Directness | Problem Areas |
|------|---------|------------|---------------|
| [Task 1] | [%] | [%] | [Where users went wrong] |

### Problem Nodes

| Location | Issue | Recommendation |
|----------|-------|----------------|
| [Path] | [What went wrong] | [Fix] |
```

---

## IA Documentation Template

When specifying information architecture:

```markdown
## Information Architecture: [Project Name]

### Overview
**Type:** Hierarchical / Sequential / Matrix / Hub-spoke / Database
**Primary users:** [User types]
**Content scale:** [Number of pages/items]

### Structure

[Sitemap in tree notation]

### Navigation

**Primary nav:** [Main navigation items]
**Secondary nav:** [Footer, utility nav]
**Utility pages:** [404, search, etc.]

### Content Types

| Type | Template | URL Pattern | Example |
|------|----------|-------------|---------|
| [Type] | [Fields] | [Pattern] | [Example] |

### Validation

| Method | Status | Key Findings |
|--------|--------|--------------|
| Card sort | ✅/Pending | [Findings] |
| Tree test | ✅/Pending | [Findings] |

### Open Questions

- [Unresolved IA decisions]
- [Areas needing user research]
```
