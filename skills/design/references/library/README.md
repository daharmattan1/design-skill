---
description: "Index of the reference library: every file, what is in it, and which job file opens it."
---
# Reference library

The depth behind the job files. Use it: for anything page-sized, open the one or two references
that fit the task. Read by section. In a large file, find the heading you need in the list below
and read that part. Never load the library wholesale.

Everything here is reference, not rule. A project's own rules, tokens and existing look come
first. Take structure and states from the library; take every color, font and size from the
project, or from the subject when the project has none.

## Visual and interface design (`design-ui/`)

### [Accessibility Guide](design-ui/accessibility-guide.md)

14 KB. Opened from: `make.md`, `review.md`, `improve.md`, `checks.md`. WCAG 2.2 AA requirements, contrast, keyboard, ARIA patterns by component, screen-reader utilities, reduced motion and a testing checklist for web UI.

Sections: Core Requirements (WCAG 2.2 AA) · Color Contrast · Keyboard Navigation · ARIA Patterns by Component · Screen Reader Utilities · Reduced Motion · Testing Checklist · Common Mistakes to Avoid · Quick Reference

### [Aesthetic Directions](design-ui/aesthetic-directions.md)

12 KB. Opened from: `make.md`, `improve.md`, `interview.md`. A vocabulary of named aesthetic directions, the one-memorable-element principle, orchestrated page-load motion and a taxonomy of default-looking choices, for describing or steering a look.

Sections: When to Use This vs the Broad Personalities · Directions · The "One Memorable Element" Principle · Motion Philosophy: Orchestrated Page Loads · Default-Look Taxonomy · Combining Directions with Personalities · When This File Helps

### [AI Slop Test](design-ui/ai-slop-test.md)

12 KB. Opened from: `review.md`, `checks.md`. A detection reference for design defaults nobody chose (the looks that make a page read as machine-made), with a quick scan, a full taxonomy by category and a worked before and after.

Sections: The Primary Question · Current AI-Default Looks · Quick 30-Second Scan · Full Taxonomy · Before/After: The Most Common Default · Practical Workflow · Related

### [Animation Patterns](design-ui/animation-patterns.md)

20 KB. Opened from: `make.md`, `improve.md`. CSS-only animation and transition patterns, a motion timing taxonomy, and a keyframe template, each with reduced-motion alternatives.

Sections: Animation Principles · Transition Utilities (Tailwind) · Common Interaction Patterns · Entrance Animations · Loading States · Modal / Dialog Animations · Dropdown / Menu Animations · Toast / Notification Animations · Accordion / Collapse · Reduced Motion Support · Timing Recommendations · Motion Timing Taxonomy · Animation CSS Template

### [Brand Context Template](design-ui/brand-context-template.md)

4 KB. Opened from: `interview.md`, `project-rules.md`. A template for writing down a product's brand context (identity, surface type, personality, differentiation, anti-references, emotional target) so reviews and new designs can judge brand fit.

Sections: Template · Usage Notes

### [Color Theory: Modern Color System Design](design-ui/color-theory.md)

9 KB. Opened from: `make.md`, `improve.md`. Practical colour-system design with OKLCH, tinted neutrals, the 60-30-10 distribution and a palette-generation workflow, with Tailwind and CSS examples.

Sections: Why OKLCH Over HSL/RGB · Tinted Neutrals · The 60-30-10 Colour Distribution · Patterns to Question · OKLCH Palette Generation Workflow · Related

### [Component Library](design-ui/component-library.md)

47 KB. Opened from: `make.md`. A catalogue of 25+ web components in HTML and Tailwind, each with variants, accessibility notes and responsive behaviour.

Sections: Component Architecture · Form Components · Buttons · Feedback Components · Navigation Components · Overlay Components · Data Display · State Components · Accordion · Modern Components (2025-2026) · Container Query Variants · Dark Mode Variants · CSS Subgrid Patterns · Component Checklist

### [Component sourcing: borrow behaviour, not the look](design-ui/component-sourcing-policy.md)

2 KB. Opened from: `make.md`. Where UI components come from and how much of their look to adopt - borrow behaviour from unstyled primitives, take the look from the project.

Sections: The policy · In one line

### [Design Foundations](design-ui/design-foundations.md)

13 KB. Opened from: `make.md`. Universal design theory (Gestalt principles, visual hierarchy, typography systems, colour theory, layout fundamentals and design personalities) for any web or UI work.

Sections: 1. Gestalt Principles · 2. Visual Hierarchy · 3. Typography Systems · 4. Colour Theory · 5. Layout Fundamentals · 6. Design Personalities · 7. Common Problems · Quick Reference

### [Design Archetypes](design-ui/design_archetypes.md)

25 KB. Opened from: `make.md`. Six project-type archetypes (SaaS landing, dashboard, content, e-commerce, portfolio, interactive evidence product) with typical sections, presets, code and anti-patterns.

Sections: Archetype Selection Guide · Archetype 1: SaaS Landing Page · Archetype 2: Dashboard/App · Archetype 3: Content/Blog · Archetype 4: E-Commerce · Archetype 5: Portfolio/Creative · Archetype 6: Interactive Evidence Product · Archetype Selection Workflow · Related Documents

### [Design System Starters](design-ui/design_system_starters.md)

14 KB. Opened from: `make.md`, `project-rules.md`. Three starter token systems (generic, placeholder brand, metaphor-named semantic) showing how to build semantic, scalable design tokens.

Sections: Starter Selection Guide · Starter 1: Generic Modern · Starter 2: Brand Template · Starter 3: Semantic System · Design System Principles Summary · Migration Path · Related Documents

### [Worked example: positioning a background image to make an underline](design-ui/example-background-image-positioning.md)

6 KB. Opened from: `improve.md`. Worked example of moving a background image, not the text, so a line in the image sits under a hero subheadline, with the full calibration log and the CSS that worked.

Sections: The problem · What was tried, and why it failed · What worked: a CSS transform on the image container · Calibration: the step-by-step log · Key learnings · Code pattern · Summary

### [Worked example: iterating a code-block colour system](design-ui/example-terminal-color-iteration.md)

8 KB. Opened from: `improve.md`. Worked example of three rounds of iterating a code-block colour palette on tired-eye feedback, ending by matching the owner's real editor theme instead of designing one.

Sections: The iteration process · Round 1: the first designed palette · Round 2: design analysis (three options presented) · Key design principles demonstrated · Contrast check (Round 2) · Round 3 (final): match the real editor, literally · Lessons for future colour work

### [Worked example: analysing a code-block colour system](design-ui/example-terminal-color-system-analysis.md)

6 KB. Opened from: `make.md`, `improve.md`. Worked example of analysing why a code-block colour system collapsed, studying a working reference, and arriving at a literal editor-theme match whose cool tones contrast with a warm brand.

Sections: The problem · Analysis · What worked: literal Solarized Dark · Why it works · The general lesson · Decision history

### [External Design Inspiration Sources](design-ui/external-inspiration.md)

2 KB. Opened from: `make.md`, `interview.md`. Curated outside sources for UI patterns and visual styles, and a filter for using them without importing a look the project does not have.

Sections: Refero Styles Library

### [Fatal Flaws & Anti-Patterns](design-ui/fatal_flaws.md)

18 KB. Opened from: `review.md`, `checks.md`. Fatal flaws and anti-patterns for web UI (accessibility, missing states, mobile, responsive breakage, default-looking design, dark mode), with before and after code and per-item pass, fail or not checked lists.

Sections: Quick Check (12 Items) · Structure Is Not Appearance: The Text-vs-Render Gap · Fatal Flaws · Moderate Anti-Patterns · Pre-Delivery Checklist · Red Flag Indicators · Default-Look Quick Reference · Related

### [Hardening Patterns](design-ui/hardening-patterns.md)

10 KB. Opened from: `improve.md`, `checks.md`. Resilience patterns for production UI (text overflow, extreme data counts, missing images, translation length, right-to-left, locale formatting, error recovery) with an edge-case checklist and defensive CSS.

Sections: Core Principle · Text Overflow · Layout Resilience · Internationalization (i18n) · Error Recovery · Edge Case Checklist · Defensive CSS · Related

### [Micro-Interactions](design-ui/micro-interactions.md)

19 KB. Opened from: `make.md`, `improve.md`. Micro-interaction patterns (hover, scroll reveal, loading, feedback, modal, accordion) in Tailwind and CSS, each with a reduced-motion alternative.

Sections: Principles · Hover States · Scroll Animations · Loading States · Feedback Patterns · Modal & Overlay Animations · Accordion/Collapse · Tailwind Animation Utilities Reference · Custom Keyframes for Tailwind Config · Related Documents

### [Modern Layout Patterns](design-ui/modern-layouts.md)

16 KB. Opened from: `make.md`. Modern layout techniques with code: container queries, bento grids, asymmetric, scroll-snap, sticky, masonry and full-bleed layouts, and responsive patterns.

Sections: Container Queries (Tailwind v4) · Bento Grid Layouts · Asymmetric Layouts · Scroll Snap · Sticky Headers and Sidebars · Masonry-Style Layouts · Full-Bleed Layouts · Responsive Patterns · Layout Quick Reference

### [Output Formats](design-ui/output_formats.md)

13 KB. Opened from: `make.md`. Deliverable formats for UI design work (raw HTML, React component, design tokens JSON, design spec, hybrid) with templates for each.

Sections: Format Selection Guide · Format 1: Raw HTML/Tailwind · Format 2: React Component · Format 3: Design Tokens JSON · Format 4: Design Spec · Format 5: Hybrid · Deliverable Checklist · Format Conversion · Related Documents

### [Page Templates](design-ui/page-templates.md)

55 KB. Opened from: `make.md`. Complete page templates (SaaS homepage, product landing, article, dashboard shell, portfolio) assembled from sections, with HTML and Tailwind code.

Sections: Template Selection Guide · Template 1: SaaS Homepage · Template 2: Product Landing · Template 3: Blog/Article · Template 4: Dashboard Shell · Template 5: Portfolio · Related Documents

### [Section Patterns](design-ui/section-patterns.md)

33 KB. Opened from: `make.md`. Full-page section patterns (heroes, social proof, features, pricing, CTAs, FAQs, footers and more) with several variants each, in HTML and Tailwind.

Sections: Hero Sections · Social Proof Sections · Feature Sections · Pricing Sections · CTA Sections · Footer Sections · FAQ Section · Newsletter Section · Related Documents

### [Starting points when a project has no rules of its own](design-ui/starting-points.md)

3 KB. Opened from: `make.md`, `interview.md`. Generic starting points (type scale, spacing, texture, personality, archetypes) for a blank project that has no design rules of its own.

Sections: Type scale · Spacing · Texture and composition · Personality · Archetype templates

### [UX Writing Guide](design-ui/ux-writing.md)

11 KB. Opened from: `make.md`, `review.md`, `improve.md`, `checks.md`. Interface text as a design dimension (error messages, buttons, form labels, empty, loading and success states, tone), with templates and before and after examples.

Sections: Core Principle · Error Messages · Button and CTA Text · Form Labels and Helper Text · Empty States · Loading States · Success States · Tone Calibration · Anti-Patterns · Related

### [Design Validation Protocol](design-ui/validation_protocol.md)

13 KB. Opened from: `make.md`, `review.md`. A step-by-step loop for designing, validating, scoring and refining a UI design, with a layout-reconception check for redesigns and copyable validation templates that mark items pass or fail.

Sections: The Loop · Phase 1: Design · Phase 2: Validate (Fatal Flaws Check) · Phase 3: Analyze (Quality Rubric) · Phase 4: Refine · Phase 5: Re-Validate · Quick Workflow · Validation Template · Iteration Limits · Related

## Flows, structure and research (`ux/`)

### [Information Architecture Patterns](ux/information-architecture.md)

12 KB. Opened from: `structure.md`. Information architecture patterns, sitemap notation, card sorting and tree testing, with templates for writing an IA down.

Sections: IA Structure Types · Hierarchical Architecture · Sequential Architecture · Matrix Architecture · Hub-and-Spoke Architecture · Sitemap Notation · Card Sorting Methods · Tree Testing · IA Documentation Template

### [Interactive Evidence Product UX](ux/interactive-evidence-products.md)

4 KB. Opened from: `make.md`, `structure.md`, `diagrams.md`. Structure and state rules for research hubs, trackers, market maps and interactive reports that must serve both a casual reader and an analyst.

Sections: Information Architecture · Primary User Jobs · Shared-State Contract · View Contract · Interaction Test · States to Draw · Visual-Reference Questions · AI-Assisted Analysis Boundary

### [Research Synthesis Frameworks](ux/research-synthesis.md)

7 KB. Opened from: `structure.md`. Frameworks for turning user research the user supplies into findings and design changes - jobs to be done, affinity mapping, insight extraction, evidence-based personas and journey maps.

Sections: Jobs-to-be-Done (JTBD) Framework · Affinity Mapping · Insight Extraction Framework · Persona Development · Journey Mapping · Research Synthesis Checklist

### [Usability Heuristics](ux/usability-heuristics.md)

10 KB. Opened from: `review.md`, `structure.md`. Jakob Nielsen's ten usability heuristics in short paraphrase, with good and bad examples, a severity scale and a heuristic evaluation process and template.

Sections: The 10 Heuristics · Severity Rating Scale · Heuristic Evaluation Process · Heuristic Evaluation Template · Quick Reference Card · Common Violations by Heuristic

### [User Flow Notation System](ux/user-flows.md)

17 KB. Opened from: `structure.md`. User flow notation, decision points, swimlanes, error and edge states, entry and exit points, and a template for writing a flow down.

Sections: Standard Shape Notation · Decision Point Notation · Swimlane Patterns · Error State Documentation · Edge Case Documentation · Entry/Exit Point Rules · Flow Documentation Checklist · Output Format Template

### [Wireframe Component Patterns](ux/wireframe-patterns.md)

14 KB. Opened from: `structure.md`. Lo-fi wireframe patterns for navigation, content, inputs and feedback, with a state matrix, annotation conventions and an output template.

Sections: Fidelity Levels · Navigation Patterns · Content Patterns · Input Patterns · Feedback Patterns · State Documentation Matrix · Annotation Conventions · Wireframe Output Template

## Diagrams and data stories (`diagrams/`)

### [Diagram grammar](diagrams/diagram-grammar.md)

5 KB. Opened from: `diagrams.md`. Diagram grammar for system diagrams, flowcharts and funnel maps - node shape follows role, nodes and edges carry semantic kinds, feedback runs from a real source to what changes, decision exits are labelled, long returns route outside the flow, and an edge checklist is run on the render.

Sections: Shape follows role · Semantic metadata · Routing rules · Edge checklist beside the generator

### [Visual Design Contract Protocol](diagrams/visual-design-contract-protocol.md)

10 KB. Opened from: `diagrams.md`. The long form of the visual design contract - fourteen sections that fix what every object, line, colour and state in a complex visual means before anything is drawn.

Sections: Trigger threshold · Core rule · Contract location · The contract · Contract-first workflow · Medium decision · Handing the contract to an image generator · Compact contract template

## Method in depth (`methods/`)

### [Copy and clarity](methods/copy-and-clarity.md)

5 KB. Opened from: `improve.md`. The method for a full interface-wording pass, with the order to work through text types, five clarity tests, rewrite tables for jargon, passive and vague text, and a report format.

Sections: The workflow · Work through text types in this order · The five clarity tests · Rewrite tables · Report format · Pitfalls

### [Design principles for building](methods/design-principles.md)

16 KB. Opened from: `make.md`. Building principles with worked code for web UI, covering mobile-first layout, component variants, accessibility, dark mode, states, motion, modern layouts, pre-design and output checklists, and notes for handing a design to whoever builds it.

Sections: Foundations when the project has none · 1. Mobile-first responsive · 2. Component architecture · 3. Accessibility first · 4. Dark mode system · 5. State patterns · 6. Animation guidelines · 7. Modern layout patterns · Quick reference: components and common patterns · Specifying a component · Notes for whoever builds it · Pre-design checklist · Output quality checklist · Further reading

### [Design system extraction](methods/design-system-extraction.md)

9 KB. Opened from: `project-rules.md`. How to read an existing project and write its design system down, with where to look, what to extract, the questions code cannot answer and a DESIGN.md output template.

Sections: Where to look and what to extract · Token categories · Questions code cannot answer · Output template · Pitfalls

### [Direction moves](methods/direction-moves.md)

7 KB. Opened from: `improve.md`. The directions for changing a design's feel (bolder, quieter, simpler or toward a named direction), kept inside the project's tokens and checked afterwards.

Sections: Before you change anything · Bolder · Quieter · Simpler · Toward a named direction · Staying inside the project's tokens · Checking a direction pass did not break anything · Diagrams and data visuals · Pitfalls

### [Hardening method](methods/hardening-method.md)

6 KB. Opened from: `improve.md`. The step-by-step method for a harden pass, covering the five categories to test, the acceptance criteria, the hardening report format, and the pitfalls.

Sections: Core principle · Workflow · The five categories · Acceptance criteria · Report format · Pitfalls · Related

### [Polish checklist](methods/polish-checklist.md)

6 KB. Opened from: `improve.md`. The full polish pass for a page that works but looks unfinished, covering visual refinement, type, spacing, interaction states, micro-interactions, content and quick edge cases, plus completion criteria.

Sections: Polish works best when · How to look · 1. Visual refinement · 2. Type hierarchy · 3. Spacing precision · 4. Interaction states · 5. Micro-interactions · 6. Content · 7. Edge cases (quick) · Report each fix · Completion criteria · Pitfalls

### [Review rubrics](methods/review-rubrics.md)

16 KB. Opened from: `review.md`. Rubrics for a full design audit, a scored critique and a usability heuristic review, with what to check under each dimension, scoring anchors, severity tiers and report structures.

Sections: 1. Full audit: six dimensions · 2. Scored critique: five dimensions · 3. Usability heuristic review

### [UX methods](methods/ux-methods.md)

6 KB. Opened from: `structure.md`. How to choose a UX deliverable (flow, wireframe, site map, research summary, usability review), the usual norms by product type, and a checklist for catching incomplete UX deliverables before handing them over.

Sections: Choosing the deliverable · Norms by product type · Checking a UX deliverable before handing it over
