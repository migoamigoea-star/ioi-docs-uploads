---
name: HR Staff Requisition — List/Dashboard
colors:
  surface: '#F8FAFC'
  surface-dim: '#E2E8F0'
  surface-bright: '#F8FAFC'
  surface-container-lowest: '#FFFFFF'
  surface-container-low: '#F1F5F9'
  surface-container: '#E2E8F0'
  surface-container-high: '#CBD5E1'
  on-surface: '#0F172A'
  on-surface-variant: '#475569'
  inverse-surface: '#1E293B'
  inverse-on-surface: '#F8FAFC'
  outline: '#CBD5E1'
  outline-variant: '#E2E8F0'
  surface-tint: '#00450D'
  primary: '#00450D'
  on-primary: '#FFFFFF'
  primary-container: '#E8F5E9'
  on-primary-container: '#00450D'
  inverse-primary: '#81C784'
  secondary: '#0051D5'
  on-secondary: '#FFFFFF'
  secondary-container: '#DBEAFE'
  on-secondary-container: '#1E40AF'
  tertiary: '#0891B2'
  on-tertiary: '#FFFFFF'
  error: '#DC2626'
  on-error: '#FFFFFF'
  error-container: '#FEE2E2'
  on-error-container: '#991B1B'
  success: '#16A34A'
  success-container: '#DCFCE7'
  warning: '#D97706'
  warning-container: '#FEF3C7'
  danger: '#DC2626'
  background: '#F8FAFC'
  on-background: '#0F172A'
  brand-green: '#00450D'
  sidebar-bg: '#FFFFFF'
  sidebar-active: '#E8F5E9'
  header-bg: '#00450D'
typography:
  display-lg:
    fontFamily: 'Segoe UI'
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
  display-md:
    fontFamily: 'Segoe UI'
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  headline-md:
    fontFamily: 'Segoe UI'
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 22px
  body-md:
    fontFamily: 'Segoe UI'
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: 'Segoe UI'
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 18px
  label-md:
    fontFamily: 'Segoe UI'
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 16px
  label-sm:
    fontFamily: 'Segoe UI'
    fontSize: 10px
    fontWeight: '700'
    letterSpacing: 0.05em
    lineHeight: 14px
  micro:
    fontFamily: 'Segoe UI'
    fontSize: 9px
    fontWeight: '700'
    lineHeight: 12px
---
# HR Staff Requisition (SR) — List/Dashboard Page

## Layout Architecture

### Desktop (1366px) — Two-Column
```
┌─────────────────────────────────────────────────────┐
│ Sidebar (240px) │         Main Content               │
│ ┌─────────────┐ │ ┌────────────────────────────────┐ │
│ │ IOI HR      │ │ │ Title: Staff Requisition  [New]│ │
│ │ Portal      │ │ │ KPI Row: 4 × Metric Cards      │ │
│ ├─────────────┤ │ ├────────────────────────────────┤ │
│ │ Dashboard   │ │ │ Filter Bar: Search | Status |  │ │
│ │ Requests    │ │ │ Department | ⟳                 │ │
│ │ Approvals   │ │ ├────────────────────────────────┤ │
│ │ Documents   │ │ │ Data Table / Gallery           │ │
│ ├─────────────┤ │ │ ReqNo | Title/Dept | Type      │ │
│ │ Help        │ │ │ Status | Requestor | Date | ⚡ │ │
│ │ Sign Out    │ │ ├────────────────────────────────┤ │
│ └─────────────┘ │ │ Pagination: 1-10 of 42  ◀ ▶   │ │
└─────────────────┴─┴────────────────────────────────┘─┘
```

### Screen Sections

#### 1. Sidebar
- Brand header: SVG icon + "HR Operations" / "People & Culture"
- "New Request" primary green CTA button
- Navigation items: Dashboard (active), Requests, Approvals, Documents
- Spacer then: Help & Support, Sign Out
- Active state: light green bg + green left border accent (3px)
- Width: 240px, full height

#### 2. Top Bar
- Page title "Staff Requisition" (20px Semi Bold)
- Page subtitle "HR / Staff Requisition" (11px secondary)
- Right side: notification bell icon + "New Request" green primary button (132px)

#### 3. KPI Row
- 4 compact metric cards in horizontal gallery
- Card 1: Total Requests (42) — icon: clipboard — green accent
- Card 2: Pending (12) — icon: clock — amber accent
- Card 3: Approved (25) — icon: checkmark — green accent
- Card 4: Draft (5) — icon: file — gray accent
- Each card: 14px number (bold), 11px label, 6px top accent border in theme color

#### 4. Filter Bar
- Search text input with search icon placeholder
- Status dropdown: All, Draft, Submitted, Pending Approval, Approved, Rejected
- Department dropdown: All, Prai, Penang, Johor, KL
- Refresh icon button (secondary)

#### 5. Data Table / Gallery
- Column headers: Request No, Title & Department, Type, Status, Requestor, Date
- Each row: 48px height, alternating subtle bg on hover
- Status as colored badge pill:
  - Draft: gray (#6B7280) on light gray (#F3F4F6)
  - Submitted: blue (#2563EB) on light blue (#DBEAFE)
  - Pending: amber (#D97706) on light amber (#FEF3C7)
  - Approved: green (#16A34A) on light green (#DCFCE7)
  - Rejected: red (#DC2626) on light red (#FEE2E2)
- People display: initial circle with name
- Action column: view icon button

#### 6. Empty State
- Centered illustration area
- "No staff requisitions found"
- Secondary text: "Create a new requisition to get started"
- "New Request" CTA button

## Responsive Behavior
- Tablet (768px): Collapsed sidebar (icon-only), two-column cards
- Mobile (375px): Full-width single column, stacked KPI cards, filter dropdown below search

## States
- **Loading**: Skeleton placeholders for KPI and table rows (pulsing gray)
- **Empty**: Illustration + descriptive text + CTA
- **Error**: Alert banner with retry button
- **Data**: Full table with pagination
