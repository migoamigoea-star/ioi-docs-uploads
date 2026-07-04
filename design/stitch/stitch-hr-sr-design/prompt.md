# Stitch Prompt: HR Staff Requisition (SR) Management Screen

## Palette
- App background: `#F8FAFC`
- Surface: `#FFFFFF`
- Border: `#CBD5E1`
- Primary: `#00450D` (green)
- Accent blue: `#0051D5`
- Success: `#16A34A`
- Warning: `#D97706`
- Danger: `#DC2626`
- Primary text: `#0F172A`
- Secondary text: `#475569`

## Typography
- Font: Inter / Segoe UI
- Display title: 24px Semi Bold
- Page title: 20px Semi Bold
- Section title: 16px Semi Bold
- Body: 14px Regular
- Labels: 12px Medium
- Badge/helper: 11px Regular

## Layout — Desktop (1366px)

### Screen Layout: Sidebar + Main Content

**Sidebar** (240px fixed):
- Brand header: IOI icon + "IOI Corp" / "HR Operations"
- "New Request" primary CTA button
- Navigation: Dashboard, Requests, Approvals, Documents
- Bottom: Support, Sign Out

**Main Content** (rest of width):
- Top bar: page title "Staff Requisition" + search input + notification bell + user avatar
- Breadcrumb: HR > SR > List
- KPI row: 4 stat cards (Total Requests: 42, Pending: 12, Approved: 25, Draft: 5) with icons
- Filter bar: search input + Status dropdown + Department dropdown + "New Request" button
- Data table: columns = Request No, Title & Department, Requisition Type, Status, Requestor, Date, Actions
- Rows with status badges (Pending = amber, Approved = green, Draft = gray, Rejected = red)
- Pagination footer: showing X to Y of Z entries + prev/next

## Key UI Components
1. Status badges: small rounded pills with dot indicator + label
2. People display: avatar initial circle + name
3. Search: left-aligned with magnifying glass icon
4. Table rows: hover highlight, clickable row overlay
5. Sidebar nav: active state with left border accent

## Responsive
- Desktop: Full two-column layout
- Tablet (768px): Collapsed sidebar as hamburger menu
- Mobile (375px): Single column, stacked cards

## Export Notes
- All colors use RGBA equivalents for Power Apps
- Use GroupContainer AutoLayout for structure
- Gallery for table rows with TemplateSize
- Status badges use colored Label with border
