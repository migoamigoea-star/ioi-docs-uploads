---
name: IOI IT Services Hub
colors:
  surface: '#faf8ff'
  surface-dim: '#d2d9f4'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3ff'
  surface-container: '#eaedff'
  surface-container-high: '#e2e7ff'
  surface-container-highest: '#dae2fd'
  on-surface: '#131b2e'
  on-surface-variant: '#41493e'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
  outline: '#717a6d'
  outline-variant: '#c0c9bb'
  surface-tint: '#2a6b2c'
  primary: '#00450d'
  on-primary: '#ffffff'
  primary-container: '#1b5e20'
  on-primary-container: '#90d689'
  inverse-primary: '#91d78a'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
  tertiary: '#323c45'
  on-tertiary: '#ffffff'
  tertiary-container: '#49535d'
  on-tertiary-container: '#bcc6d2'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#acf4a4'
  primary-fixed-dim: '#91d78a'
  on-primary-fixed: '#002203'
  on-primary-fixed-variant: '#0c5216'
  secondary-fixed: '#dbe1ff'
  secondary-fixed-dim: '#b4c5ff'
  on-secondary-fixed: '#00174b'
  on-secondary-fixed-variant: '#003ea8'
  tertiary-fixed: '#dae3f0'
  tertiary-fixed-dim: '#bdc8d3'
  on-tertiary-fixed: '#131d25'
  on-tertiary-fixed-variant: '#3e4852'
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
typography:
  display:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-lg:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  headline-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
  label-bold:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.02em
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
  code:
    fontFamily: Courier Prime
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  base: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 24px
  margin: 24px
  column_count: '12'
---

## Brand & Style
This design system is engineered for high-density enterprise environments, specifically tailored for IT operations and administrative workflows. The brand personality is rooted in reliability, precision, and efficiency. It prioritizes data clarity over decorative flair, adopting a **Corporate / Modern** aesthetic that aligns with Microsoft M365 and Power Apps ecosystems.

The UI should evoke a sense of professional calm and control. By utilizing a high-density layout and a utilitarian visual language, the design system ensures that IT professionals can scan large volumes of information and navigate complex approval chains without cognitive overload. There are no gradients or non-functional animations; every element exists to support a specific user task.

## Colors
The palette is dominated by neutral slate tones to provide a low-fatigue environment for long-duration usage. 
- **Primary Green** (#1B5E20) is reserved for brand identification and the "Final Action" in a workflow (e.g., Approve, Submit).
- **Accent Blue** (#2563EB) denotes interactivity, such as navigation links, secondary buttons, and active selection states.
- **Semantic Colors** (Success, Warning, Danger) use high-contrast pairings to ensure critical system statuses are immediately identifiable during rapid scanning.
- **Surface and Background**: A subtle distinction between the app background (#F8FAFC) and white cards (#FFFFFF) creates a clear containment strategy for data modules.

## Typography
The system utilizes **Inter** (as a high-quality substitute for system-sans) to ensure maximum legibility at small sizes. The hierarchy is tight and disciplined. 

- **Headings**: Limited to Medium (600) weight to provide structure without overwhelming the page content.
- **Data Labels**: Use `label-bold` or `label-md` for field headers and metadata, often paired with `text_secondary_hex` to create a clear distinction from user-inputted data.
- **Density**: The base body size is 14px, allowing for significant information density while remaining accessible. Monospaced `code` styling is used for Ticket IDs, IP addresses, and system logs.

## Layout & Spacing
The layout follows a **Fixed-Fluid Hybrid** model. The left navigation sidebar is fixed at 240px (collapsible to 64px), while the main content area utilizes a 12-column fluid grid with 24px gutters.

- **Grid**: Use 12 columns for desktop, 6 columns for tablet, and a single column stack for mobile. 
- **Rhythm**: All vertical spacing is a multiple of 4px. Use `16px` (md) for internal card padding and `24px` (lg) for section separation.
- **Alignment**: Forms should typically span 6 columns on desktop to prevent excessively long line lengths, while data tables should span the full 12 columns.

## Elevation & Depth
Depth is handled primarily through **Tonal Layers** and **Low-Contrast Outlines**. 
- **Level 0 (Background)**: #F8FAFC.
- **Level 1 (Cards/Surface)**: #FFFFFF with a 1px border (#CBD5E1) and a very subtle ambient shadow (Y: 1px, Blur: 2px, 5% Opacity Black).
- **Level 2 (Popovers/Modals)**: Higher elevation with a more pronounced shadow (Y: 4px, Blur: 12px, 10% Opacity Black) to indicate temporary overlay.

Avoid backdrop blurs or transparency. Depth should feel physical and structured, like stacked paper.

## Shapes
The design system uses a **Soft (0.25rem / 4px)** base roundedness to maintain a professional, slightly technical appearance. 
- **Standard UI (Inputs, Buttons, Cards)**: 6px to 8px radius.
- **Status Chips**: `rounded-full` (pill-shaped) to distinguish them immediately from buttons and input fields.
- **Icons**: Contained within square or 4px-radius housings.

## Components
- **Navigation**: Vertical sidebar on the left. Active states use a 4px left-border accent in Primary Green and a light gray background wash.
- **Buttons**:
    - *Primary*: Solid #1B5E20, white text. High-emphasis actions.
    - *Secondary*: Outline #2563EB or light blue wash.
- **Tables**: Row-based with 1px border-bottom (#CBD5E1). Use zebra striping (#F8FAFC) on alternate rows. Hover state should apply a subtle blue tint (#EFF6FF).
- **Forms**: Input fields use 1px borders. Focused state uses a 2px blue ring. Mandatory fields are marked with a red asterisk (*) placed after the label.
- **Status Chips**: Use a light background version of the semantic color (e.g., Light Green background for "Success") with dark, high-contrast text for accessibility.
- **Timeline**: A vertical line (2px wide, #CBD5E1) with circular nodes. Completed stages use Primary Green; active stages use Accent Blue; pending stages use Neutral Gray.
- **Cards**: Use for grouping related data. Must include a header row with a bottom border if the card contains a table or list.