---
name: HR Job Description — List/Dashboard
colors:
  surface: '#F8FAFC'
  primary: '#00450D'
  on-primary: '#FFFFFF'
  primary-container: '#E8F5E9'
  on-primary-container: '#00450D'
  secondary: '#0051D5'
  secondary-container: '#DBEAFE'
  on-secondary-container: '#1E40AF'
  error: '#DC2626'
  error-container: '#FEE2E2'
  success: '#16A34A'
  success-container: '#DCFCE7'
  warning: '#D97706'
  warning-container: '#FEF3C7'
  background: '#F8FAFC'
  on-background: '#0F172A'
  on-surface: '#0F172A'
  on-surface-variant: '#475569'
  outline: '#CBD5E1'
  sidebar-bg: '#FFFFFF'
  sidebar-active: '#E8F5E9'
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
  body-md:
    fontFamily: 'Segoe UI'
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: 'Segoe UI'
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 16px
---
# HR Job Description (JD) — List/Dashboard Page

## Layout Architecture

### Desktop (1366px) — Two-Column
```
┌─────────────────────────────────────────────────────┐
│ Sidebar (240px) │         Main Content               │
│ ┌─────────────┐ │ ┌────────────────────────────────┐ │
│ │ HR          │ │ │ Title: Job Description    [New]│ │
│ │ Operations  │ │ │ KPI Row: 4 × Metric Cards      │ │
│ ├─────────────┤ │ ├────────────────────────────────┤ │
│ │ Dashboard   │ │ │ Filter Bar: Search | Status |  │ │
│ │ Requests    │ │ │ Department | ⟳                 │ │
│ │ Approvals   │ │ ├────────────────────────────────┤ │
│ │ Documents   │ │ │ Data Table: ReqNo | Title/Dept │ │
│ ├─────────────┤ │ │ | Type | Status | Requestor |  │ │
│ │ Help        │ │ │ Date | ⚡                      │ │
│ │ Sign Out    │ │ ├────────────────────────────────┤ │
│ └─────────────┘ │ │ Pagination + Empty State       │ │
└─────────────────┴─┴────────────────────────────────┘─┘
```

## Screen Sections

### 1. Sidebar (240px)
- Brand header: "HR" badge + "HR Operations"
- "+ New Request" green primary CTA
- Nav: Dashboard (active), Requests, Approvals, Documents
- Footer: "HR Portal v1.0"

### 2. Top Bar
- Title: "Job Description" (22px Semi Bold)
- Subtitle: "HR / Job Description" (11px)
- Right: "New Request" green button (140px)

### 3. KPI Row (4 metrics)
- Total Records | Pending | My Records | Completed
- Styled cards with color-coded accent bars
- Values in 24px Bold, labels in 12px secondary

### 4. Filter Bar
- Search input with placeholder "Search by title, requestor..."
- Status dropdown: All, Draft, Submitted, Pending Approval, Approved, Rejected
- Department dropdown: All, Prai, Penang, Johor, KL
- Refresh button (outlined)

### 5. Data Table
- Column headers: REQUEST NO, TITLE & DEPARTMENT, TYPE, STATUS, REQUESTOR, DATE
- Row height: 52px
- Status badges: colored pills with dot indicator
- Requestor avatar: initial circle with name

### 6. Pagination Footer
- "Showing X of Y entries"
- Previous/Next page controls

### 7. Empty State
- "No job descriptions found"
- "Create a new job description to get started"
- "New Request" CTA button
- Visible when gallery has 0 items
