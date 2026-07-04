---
name: HR Interview Pipeline — List/Dashboard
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
  sidebar-bg: '#FFFFFF'
  sidebar-active: '#E8F5E9'
typography:
  display-lg:
    fontFamily: 'Segoe UI'
    fontSize: 24px
    fontWeight: '700'
  display-md:
    fontFamily: 'Segoe UI'
    fontSize: 20px
    fontWeight: '600'
  body-md:
    fontFamily: 'Segoe UI'
    fontSize: 14px
    fontWeight: '400'
  label-md:
    fontFamily: 'Segoe UI'
    fontSize: 11px
    fontWeight: '600'
---
# HR Interview Pipeline (INTERVIEWDB) — List/Dashboard Page

## Layout Architecture

Same two-column layout as SR/JD:
- 240px sidebar | full-height main content
- Top bar with title + "New Entry" button
- 4 KPI metric cards (Total Candidates, Active Pipeline, Interviewed, Hired)
- Filter bar with search + Status dropdown + Stage dropdown + Refresh
- Data table with candidate details
- Pagination footer
- Empty state

## Screen Sections

### 1. Sidebar
Same branded sidebar: "HR" icon + "HR Operations" heading

### 2. Top Bar
- Title: "Interview Pipeline" (22px)
- Subtitle: "HR / Interview Database"
- Right: "New Entry" button

### 3. KPI Row
- Total Candidates → actual count from HR_InterviewPipeline
- Active Pipeline → count of candidates in screening/stage
- Interviewed → completed interviews
- Hired → placed candidates

### 4. Filter Bar
- Search: "Search candidates, pipeline entries..."
- Stage dropdown: All, Screening, Interview, Offer, Hired, Rejected
- Department/Role filter: All dropdown
- Refresh button

### 5. Data Table
- Columns: Pipeline No, Candidate, Stage (badge), Owner, Date
- Stage badges: colored pills (Screening=blue, Interview=amber, Offer=green, Hired=green+bold, Rejected=red)

### 6. Empty State
- "No candidates in the pipeline"
- "Add a new candidate to get started"
