---
name: Corporate Service Framework
colors:
  surface: '#f9f9ff'
  surface-dim: '#d9dae0'
  surface-bright: '#f9f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3fa'
  surface-container: '#ededf4'
  surface-container-high: '#e7e8ee'
  surface-container-highest: '#e1e2e8'
  on-surface: '#191c20'
  on-surface-variant: '#424751'
  inverse-surface: '#2e3035'
  inverse-on-surface: '#f0f0f7'
  outline: '#727782'
  outline-variant: '#c2c6d2'
  surface-tint: '#225fa4'
  primary: '#00386b'
  on-primary: '#ffffff'
  primary-container: '#004f93'
  on-primary-container: '#9ac2ff'
  inverse-primary: '#a5c8ff'
  secondary: '#006d33'
  on-secondary: '#ffffff'
  secondary-container: '#75f999'
  on-secondary-container: '#007236'
  tertiary: '#4e3100'
  on-tertiary: '#ffffff'
  tertiary-container: '#6d4600'
  on-tertiary-container: '#ffb02f'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d4e3ff'
  primary-fixed-dim: '#a5c8ff'
  on-primary-fixed: '#001c3a'
  on-primary-fixed-variant: '#004785'
  secondary-fixed: '#78fc9c'
  secondary-fixed-dim: '#5adf82'
  on-secondary-fixed: '#00210b'
  on-secondary-fixed-variant: '#005225'
  tertiary-fixed: '#ffddb4'
  tertiary-fixed-dim: '#ffb952'
  on-tertiary-fixed: '#291800'
  on-tertiary-fixed-variant: '#633f00'
  background: '#f9f9ff'
  on-background: '#191c20'
  surface-variant: '#e1e2e8'
typography:
  headline-xl:
    fontFamily: Work Sans
    fontSize: 40px
    fontWeight: '700'
    lineHeight: 48px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Work Sans
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Work Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Work Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-sm:
    fontFamily: Work Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 16px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 48px
  max-width: 1440px
---

## Brand & Style

This design system is engineered for high-stakes HR environments where precision, efficiency, and institutional trust are paramount. The brand personality is professional and steadfast, designed to minimize cognitive load during complex administrative tasks. 

The aesthetic follows a **Corporate / Modern** movement, characterized by:
- **Clarity over Ornamentation:** Every visual element serves a functional purpose.
- **Systematic Order:** Heavy reliance on a structured grid to manage data density.
- **Trust-Oriented Cues:** A palette of deep blues and grounded neutrals to evoke stability.
- **Refined Interactivity:** Subtle transitions and clear feedback states that respect the user's focus.

The target audience consists of HR professionals and employees requiring an interface that feels like a reliable tool rather than a social experience.

## Colors

The color strategy uses a logic-driven hierarchy to guide users through HR workflows.

- **Primary (#004F93):** Used for global navigation, primary actions (Submit, Save), and brand-critical elements. It establishes the "Corporate" backbone of the UI.
- **Secondary (#00A651):** Reserved for positive outcomes, success states, and "Approved" status badges.
- **Semantic Accents:** Amber (#FFAA00) is strictly for pending or warning states, while Red (#C41B1C) is used for errors and "Rejected" statuses.
- **Background (#F0F5FA):** A cool-toned neutral that reduces eye strain and distinguishes the background layer from the white cards and content containers.

## Typography

The typography system utilizes **Work Sans** for headings to provide a grounded, professional structure, and **Inter** for body and UI elements due to its exceptional legibility in data-heavy layouts.

- **Headlines:** Use tight letter-spacing on larger sizes to maintain a compact, authoritative feel.
- **Body Text:** Inter's high x-height ensures that employee records and form data remain readable at smaller sizes.
- **Labels:** Use `label-md` for form field headers and column headers, often paired with a subtle secondary text color to maintain hierarchy.

## Layout & Spacing

The layout is based on a **12-column Fluid Grid** for desktop and a **4-column grid** for mobile. 

- **Data Density:** While the grid is fluid, a generous 24px gutter is maintained to prevent information from feeling cluttered.
- **Spacing Rhythm:** All spacing must be a multiple of 4px. Use `lg` (24px) for major component grouping and `md` (16px) for internal padding within cards and forms.
- **Navigation Layout:** The home screen uses a centered container with a maximum width of 1440px. Sub-modules use a vertical left-hand navigation or a top-tabbed system depending on the hierarchy depth.

## Elevation & Depth

Visual hierarchy is established through a combination of **Tonal Layers** and **Ambient Shadows**.

- **Level 0 (Background):** The `#F0F5FA` surface. No shadows.
- **Level 1 (Cards/Containers):** White surfaces used for the main content. These feature a very soft, diffused shadow: `0px 4px 12px rgba(0, 79, 147, 0.05)`. Note the subtle blue tint in the shadow to harmonize with the primary color.
- **Level 2 (Dropdowns/Modals):** Elements that float above the main UI. These use a more pronounced shadow: `0px 8px 24px rgba(0, 0, 0, 0.12)`.
- **Interactive States:** Buttons and interactive cards slightly "lift" on hover, increasing shadow spread to provide tactile feedback.

## Shapes

The design system uses a **Soft** shape language to balance professional rigidity with modern approachability.

- **Standard Elements:** Input fields, buttons, and small components use a 0.25rem (4px) corner radius.
- **Cards/Containers:** Large surface containers and dashboard widgets use a 0.5rem (8px) radius to create a distinct visual boundary.
- **Status Badges:** Use a fully rounded "pill" shape (rounded-full) to distinguish them from interactive buttons.

## Components

### Buttons
- **Primary:** Solid `#004F93` with white text. 4px radius.
- **Secondary:** Outline of `#004F93` with `#004F93` text.
- **Ghost:** No background or border, used for low-priority actions in headers.

### Data Lists & Galleries
- **Alternating Rows:** Use white for primary rows and `#F8FAFC` (a lighter tint of the background) for alternating rows to improve horizontal scanning.
- **Hover State:** Rows should highlight with a 2px left-border of the primary color on hover.

### Form Fields
- **Default:** 1px border (#D1D5DB), 4px radius, Inter font.
- **Active/Focus:** 2px border of `#004F93` with a subtle outer glow.
- **Validation:** Error states must include a `#C41B1C` border and a supporting icon for accessibility.

### Cards & KPI Widgets
- **Structure:** White background, 8px radius, Level 1 elevation.
- **KPI Cards:** Feature a large `headline-lg` value and a `label-sm` title. Trends (up/down) should use semantic colors (Green/Red).

### Status Badges
- **Approved:** Background: `rgba(0, 166, 81, 0.1)`, Text: `#00A651`.
- **Pending:** Background: `rgba(255, 170, 0, 0.1)`, Text: `#B27700`.
- **Rejected:** Background: `rgba(196, 27, 28, 0.1)`, Text: `#C41B1C`.