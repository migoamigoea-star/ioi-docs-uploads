# Design System: Industrial Operations (ITSSR)

## Overview
This design system is tailored for high-density enterprise operations and industrial support portals. It emphasizes structural clarity, color-coded status tracking, and efficient data entry for complex workflows.

## Visual Identity
- **Primary Brand Color**: #0F2D4E (IOI Navy) - Used for primary navigation, section headers, and high-level branding.
- **Accent Color**: #1E88E5 (Sky Blue) - Used for primary actions, active states, and focus indicators.
- **Functional Palette**:
  - **Success**: #2E7D32 (Green) - For completed steps and success states.
  - **Warning**: #E65100 (Amber) - For notified/pending actions.
  - **Info**: #1565C0 (Blue) - For submitted states and informational badges.
  - **Neutral**: #F4F6F8 (Fog) / #ECEFF1 (Mist) - For background surfaces and secondary borders.

## Typography
- **Primary Font**: Hanken Grotesk / Segoe UI (Sans-serif)
- **Hierarchy**:
  - **Page Titles**: Bold, 16-18px, Navy.
  - **Section Headers**: Semi-bold, 11px, All-caps, Sky Blue on Navy background.
  - **Field Labels**: Semi-bold, 11px, Slate Grey.
  - **Input Text**: Regular, 12-13px, Dark Slate.

## Components

### 1. Form Sections
- **Style**: Contained within white cards with a 1px border (#CFD8DC) and 8px border-radius.
- **Header**: Navy background (#0F2D4E) with Sky Blue (#90CAF9) uppercase text and numeric indicators (e.g., "01 REQUESTOR DETAILS").

### 2. Workflow Stepper
- **Layout**: Horizontal progress bar at the top of the screen.
- **States**:
  - **Completed**: Green circle with a checkmark.
  - **Active**: Blue circle with white number and shadow.
  - **Pending**: Grey circle with border and muted text.

### 3. Status Badges
- **Usage**: Small, rounded labels for categories and ticket statuses.
  - `badge-blue`: Light blue background, navy text.
  - `badge-amber`: Light orange background, dark orange text.
  - `badge-green`: Light green background, dark green text.

### 4. Input Fields
- **Standard**: 1px border, 5px radius, 30px height.
- **Filled/Read-only**: Light grey background (#F4F6F8).
- **Focused**: Sky blue border with subtle outer glow.

### 5. Buttons
- **Primary**: Solid Sky Blue (#1E88E5), white text, bold font.
- **Secondary**: Light grey (#ECEFF1) with 1px border and slate text.
- **Action Icons**: Use of symbols (e.g., "+", "→", "✓") to reinforce button intent.

## Layout Principles
- **Grid**: Multi-column field rows (usually 2 or 3 columns) with consistent 12px gaps.
- **Spacing**: Generous 14-16px padding within form sections.
- **Sidebars**: High-contrast navy sidebars for navigation with subtle dot indicators for active states.
