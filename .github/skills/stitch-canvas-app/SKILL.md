---
name: stitch-canvas-app
description: Generate professional Microsoft Power Apps Canvas App UI designs using Google Stitch, optimized for IOI Domino-to-M365 migration screens. Converts form requirements into Stitch prompts that produce production-ready .pa.yaml-compatible layouts with enterprise M365 styling, responsive variants, and Power Apps Source Code v3 constraints.
argument-hint: "Describe the Canvas App screen or workflow to design (e.g., 'CIR Cafeteria Inspection List')"
user-invocable: true
---

# Google Stitch — Canvas App UI Designer

Use Google Stitch to generate production-ready Canvas App UI designs for IOI Power Apps screens. This skill produces layouts optimized for `.pa.yaml` Source Code v3 conversion with enterprise M365 styling, responsive breakpoints, and Power Apps control mapping.

---

> 🆕 **Cross-Reference**: `design/IOI-CANVAS-SCREEN-SPEC.md` is the mandatory Canvas App screen requirement specification (26 sections). Before converting a Stitch design to Canvas YAML, the implementing agent MUST read the spec — layout dimensions in Section 2, typography mapping in Section 3, color system in Section 4, container strategy in Section 5, and the 18 compliance gates in Section 13.

## When to Use

| Trigger | Example |
|---------|---------|
| Design a new Canvas App screen | "Create a cafeteria inspection list screen" |
| Generate Stitch prompt for a form | "Design the New Inspection form with checklist" |
| Create detail/review layout | "Inspection detail with sidebar workflow" |
| Build multi-screen app flow | "List → New → Detail screens for CIR" |
| Plan Canvas migration from TSX | "Convert this React screen to Canvas via Stitch" |

---

## Visual Direction

### Palette
| Token | Hex | Usage |
|-------|-----|-------|
| App background | `#F8FAFC` | Screen backgrounds |
| Surface | `#FFFFFF` | Cards, containers |
| Border | `#CBD5E1` | Dividers, outlines |
| Primary | `#1B5E20` | Primary actions, headers |
| Accent blue | `#2563EB` | Hyperlinks, secondary CTAs |
| Success | `#16A34A` | Pass, Approved status |
| Warning | `#D97706` | Pending, Draft status |
| Danger | `#DC2626` | Fail, Rejected status |
| Primary text | `#0F172A` | Body, headings |
| Secondary text | `#475569` | Labels, captions |

### Typography
- **Font**: Segoe UI (or close system font)
- **Headings**: Semi Bold
- **Body**: Regular
- **Labels**: 12-14px secondary text

### Spacing & Shapes
- Card radius: 6-8px
- Subtle borders on cards
- Minimal shadow elevation
- Auto-layout spacing (compatible with Power Apps GroupContainer)

---

## Screen Type Templates

### Screen 1 — List/Index View
- Header card: Eyebrow label, title, primary action button
- KPI row: 4 compact metric cards (Total, Pending, Reviewed, Closed)
- Search bar with placeholder
- Status filter tabs (All, Draft, Submitted, Reviewed, Closed)
- Records gallery/list with: ID, site, assignee, date, status badge
- Empty state pattern

### Screen 2 — New/Edit Form
- Header: Title, subtitle, back button
- Section card(s) grouping related fields
- Form controls: dropdown, text input, date picker, multiline, radio
- Repeatable checklist/add-item pattern with gallery
- Bottom action bar: secondary (Save Draft) + primary (Submit)

### Screen 3 — Detail/Review
- Back button + title + status badge
- Info bar (assignee, date, time)
- Section cards for details, results, remarks
- Sidebar: workflow timeline + action buttons (desktop)
- Not-found/error state

---

## Power Apps Translation Constraints

Design output must be convertible to Power Apps Source Code v3 `.pa.yaml`:

- **Containers**: Use `GroupContainer` for all layout groups
- **Text**: `ModernText` for labels/headings
- **Inputs**: `ModernTextInput`, `Classic Dropdown`, `Classic DatePicker`, `Classic Radio`
- **Actions**: `Button` for all clickable elements
- **Lists**: `Gallery` for record lists and checklist items
- **Decorations**: `Circle` for status dots, `Label` for static text
- **Avoid**: Custom SVG-heavy UI, animations, deep card nesting

### Responsive Variants
| Breakpoint | Layout |
|------------|--------|
| Desktop | Two-column detail with sidebar |
| Tablet | Stacked cards, two-column field rows |
| Mobile | Single column, sticky bottom actions |

---

## CIR Example — Cafeteria Inspections App

This skill ships with a complete Cafeteria Inspection (CIR) example covering all three screen types linked by a SharePoint data model:

**Data Source**: `MainDBHR` (parent) + `MainDB_HR_Ext_Cafeteria` (child checklist)

**Parent Fields**: `FormCode=CIR`, `CurrentStatus`, `CIR_Num`, `CIR_Site`, `CIR_Inspector`, `CIR_InsDate`, `CIR_InsTime`, `CIR_Remarks`, `CIR_SubmittedBy`, `CIR_SubmittedDate`, `CIR_ReviewedBy`, `CIR_ReviewedDate`

**Child Fields**: `ParentID`, `ParentFormCode`, `ChecklistType`, `ChecklistItem`, `ChecklistStatus`, `ChecklistRemarks`

### Output Requirements
- Clean, editable screens with named sections
- Realistic Power Apps Canvas layout
- Sample content (not lorem ipsum)
- Finished internal HR operations app aesthetic
