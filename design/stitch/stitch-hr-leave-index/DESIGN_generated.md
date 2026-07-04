---
name: HR Leave Portal — Industrial Operations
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
  surface-tint: '#1B5E20'
  primary: '#1B5E20'
  on-primary: '#FFFFFF'
  primary-container: '#4CAF50'
  on-primary-container: '#0D4B11'
  inverse-primary: '#81C784'
  secondary: '#2563EB'
  on-secondary: '#FFFFFF'
  secondary-container: '#60A5FA'
  on-secondary-container: '#1D4ED8'
  tertiary: '#0891B2'
  on-tertiary: '#FFFFFF'
  tertiary-container: '#22D3EE'
  on-tertiary-container: '#155E75'
  error: '#DC2626'
  on-error: '#FFFFFF'
  error-container: '#FEE2E2'
  on-error-container: '#991B1B'
  primary-fixed: '#E8F5E9'
  primary-fixed-dim: '#A5D6A7'
  on-primary-fixed: '#1B5E20'
  on-primary-fixed-variant: '#2E7D32'
  secondary-fixed: '#DBEAFE'
  secondary-fixed-dim: '#93C5FD'
  on-secondary-fixed: '#1E3A5F'
  on-secondary-fixed-variant: '#2563EB'
  background: '#F8FAFC'
  on-background: '#0F172A'
  success: '#16A34A'
  warning: '#D97706'
  danger: '#DC2626'
  info: '#2563EB'
  brand-green: '#1B5E20'
  soft-blue: '#EFF6FF'
  fog: '#F8FAFC'
  ice: '#F1F5F9'
  mist: '#E2E8F0'
  slate: '#475569'
  border-subtle: '#E2E8F0
typography:
  headline-lg:
    fontFamily: Segoe UI
    fontSize: 18px
    fontWeight: '700'
    lineHeight: 24px
  headline-md:
    fontFamily: Segoe UI
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 22px
  headline-sm:
    fontFamily: Segoe UI
    fontSize: 14px
    fontWeight: '700'
    lineHeight: 20px
  body-md:
    fontFamily: Segoe UI
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Segoe UI
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 18px
  label-md:
    fontFamily: Segoe UI
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 16px
  label-sm:
    fontFamily: Segoe UI
    fontSize: 10px
    fontWeight: '700'
    letterSpacing: 0.05em
    lineHeight: 14px
  micro:
    fontFamily: Segoe UI
    fontSize: 9px
    fontWeight: '700'
    lineHeight: 12px
---
# HR Leave Index — List/Index Page

## Screen Structure

### Layout
- Full-width desktop layout (2560x2048)
- Left sidebar: 224px dark brand navigation panel
- Main content area: fills remaining width
- Auto-layout vertical flow for content sections

### Header Section
- Breadcrumb: `HR > Leave > Index`
- Title: "Leave Applications" (headline-lg, semi-bold)
- Right side: Create New Leave button (green primary)

### KPI Metrics Row
- 4 compact metric cards in horizontal row
- Cards: Total Records, Submitted/Pending, My Requests, Approved
- Each card: icon, metric label (micro), metric value (headline-lg), subtle border
- Color accents per card: brand/green, warning/amber, info/blue, success/green

### Filter Bar
- Search input with placeholder "Search by title, requestor, status..."
- Status dropdown: All, Draft, Submitted, Approved, Rejected, Returned
- Date filter: All dates, Last 7 days, Last 30 days, This year
- Owner filter: All requestors, (dynamic list)
- Compact horizontal layout with spacing

### Records Gallery
- Horizontal scrollable table-like list
- Row columns: Record No, Title, Requestor, Status (badge), Submitted Date, Actions
- Status badges colored: Draft=slate, Submitted=blue, Approved=green, Rejected=red, Returned=amber
- Each row: subtle border, hover highlight
- Pagination at bottom: page numbers, Previous/Next

### Empty State
- Centered icon, "No leave records found" heading
- Subtitle: "Create a new leave request to get started"
- Action button: "Create Leave Request"

### Action Bar (Bottom)
- Left: Back to Dashboard button (secondary)
- Right: New Leave Request (primary green)

## Color Tokens
- Screen background: #F8FAFC
- Sidebar background: #FFFFFF
- Card surfaces: #FFFFFF
- Primary brand: #1B5E20 (green)
- Accent blue: #2563EB
- Success: #16A34A
- Warning: #D97706
- Danger: #DC2626
- Text primary: #0F172A
- Text secondary: #475569
- Border: #E2E8F0

## Typography
- Headings: Segoe UI, semi-bold
- Body: Segoe UI, regular 13px
- Labels: Segoe UI, semi-bold 11px
- Status badges: Segoe UI, bold 10px uppercase
- Metric values: Segoe UI, bold 18px

## Spacing
- Section gap: 24px
- Card padding: 16px
- Field column gap: 12px
- Container padding: 28px horizontal, 24px vertical
- Border radius: 8px cards, 6px buttons
