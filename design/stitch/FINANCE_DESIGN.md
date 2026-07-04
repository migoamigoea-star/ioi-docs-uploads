# IOI Finance Department - Stitch Design System

## Brand Identity
- **Department**: Finance
- **Code**: FIN
- **Portal**: ioi-portal-fin
- **Role**: Financial operations — vendor registration, insurance claims, capital appropriations, reversal service entry

## Palette (Stitch Finance)
| Token          | Hex       | Usage                             |
| -------------- | --------- | --------------------------------- |
| App background | `#F8FAFC` | Screen backgrounds                |
| Surface        | `#FFFFFF` | Cards, containers                 |
| Border         | `#CBD5E1` | Dividers, card outlines           |
| Primary        | `#003D6B` | Deep navy — headers, primary CTAs |
| Secondary      | `#152F50` | Darker navy — sidebar header      |
| Accent blue    | `#2563EB` | Hyperlinks, secondary CTAs        |
| Success        | `#16A34A` | Approved, green status            |
| Warning        | `#D97706` | Pending, Draft, amber status      |
| Danger         | `#DC2626` | Rejected, red status              |
| Primary text   | `#0F172A` | Body, headings                    |
| Secondary text | `#475569` | Labels, captions, metadata        |

## Typography
- **Font**: Segoe UI
- **Headings**: 20px Semi Bold
- **Section titles**: 15-16px Semi Bold
- **Body/labels**: 11-12px
- **Metadata**: 10px

## Spacing & Shapes
- Card radius: 8px
- Card border: 1px solid `#E2E8F0`
- Sidebar width: 224px
- Content padding: 22px L/R, 18px top, 22px bottom
- Gap between sections: 14px
- Sidebar shadow: subtle elevation

---

## Screen Suite Overview

### Screen 1 — Finance Vendor Module (Module Dashboard)
- **File**: 100_Finance_Vendor_Module
- **Purpose**: Landing page for vendor registration module
- **FormCode filter**: VENDREGIFINA
- **Contents**:
  - Left sidebar (224px): navy header with "Finance Department Portal", nav gallery (Dashboard, My Submissions, Forms, Approvals, Help), search bar, footer
  - Main content:
    - Top bar: "Finance Vendor Module" title + "New Request" primary button
    - 4 KPI metric cards (Total, Pending, My records, Approved)
    - Overview cards gallery showing recent records with title, status, description
    - Activity panel (Recent Activity) — empty state with guidance

### Screen 2 — Finance Insurance Module (Module Dashboard)
- **File**: 098_Finance_Insurance_Module
- **Purpose**: Landing page for insurance claim module
- **FormCode filter**: INSUCLAI
- **Contents**: Same layout as Screen 1
  - Sidebar, top bar, 4 KPIs, overview cards, activity panel

### Screen 3 — Finance CAR New (New/Edit Form)
- **File**: 101_Finance_CAR_New
- **Purpose**: Create a new Capital Appropriation Request
- **FormCode**: CAR
- **Contents**:
  - Sidebar (same as above)
  - Main content:
    - Top bar: "Finance CAR New" title + "Submit" button
    - 4 KPI metric cards
    - Form card: "Request Details" section title, field gallery (Request Title*, Requestor, Department, Priority, Required Date, Business Justification)
    - Bottom action bar: "Save Draft" (secondary) + "Submit" (primary)
    - Submission Profile card (metadata)
    - Validation Checklist card
    - Workflow Preview card
    - Production Gaps card

### Screen 4 — Finance CAR Detail (Detail/Review)
- **File**: 103_Finance_CAR_Detail
- **Purpose**: View details of a CAR record
- **FormCode**: CAR
- **Contents**:
  - Sidebar + top bar + KPIs
  - Form fields in read-only mode
  - Record Header card (reference, form, dept, status, owner, created on, source list)
  - Workflow Progress card (4-step workflow timeline)
  - Activity Timeline card
  - Production Gaps card
  - Action bar: "Refresh" (secondary) + "Back" (primary)

### Screen 5 — Finance RSES New (New/Edit Form)
- **File**: 105_Finance_RSES_New
- **Purpose**: Create a new Reversal Service Entry Sheet
- **FormCode**: RSES
- **Contents**: Identical layout to Screen 3 with RSES-specific patch fields

### Screen 6 — Finance RSES Detail (Detail/Review)
- **File**: 106_Finance_RSES_Detail
- **Purpose**: View details of a RSES record
- **FormCode**: RSES
- **Contents**: Identical layout to Screen 4 with RSES-specific extension fields (Company, Requestor, Approver, Department, Phone Ext, Site, SES No, PO Item No, SES Approval Date, Justification)

## Enterprise Design Principles
- Clean card-based layout with generous whitespace
- All data on white surface cards with subtle borders
- Consistent 8px border radius on all cards
- Sidebar navigation with active state highlight (soft blue bg)
- KPI cards in horizontal row — auto-sizing
- Empty states with actionable guidance
- Read-only detail fields for viewing, editable fields for new forms
