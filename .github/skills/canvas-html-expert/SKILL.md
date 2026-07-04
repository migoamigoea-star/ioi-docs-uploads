---
name: canvas-html-expert
description: "Expert in designing and generating HTML content for Power Apps Canvas App HtmlText controls. Use when: creating branded banners, status badges, alert bars, inline formatted text, rich data displays, flexbox layouts, SVG icons, KPI cards, or any visual element rendered via HtmlText@0.0.45 / HtmlViewer@2.1.0 inside .pa.yaml screens. Also use when: converting a visual design into inline CSS + HTML for Canvas Apps, debugging HtmlText rendering issues, or optimizing HtmlText performance in galleries."
user-invocable: true
argument-hint: "Describe the visual element or layout you need rendered in HtmlText"
---

# Canvas HTML Expert

Design and generate production-ready HTML content for Power Apps Canvas App `HtmlText` controls.

When a screenshot is supplied, default to screenshot-first replication for the
assigned visual region. Match structure, spacing, typography, and font sizing as
closely as Canvas HTML rendering permits.

---

## When to Use

| Trigger | Example |
|---------|---------|
| Branded header / badge | "Create an IOI brand logo badge" |
| Status banner or alert | "Red alert bar for emergency mode" |
| Inline rich text | "Bold the status word in a sentence" |
| KPI card with numbers | "Card showing 3 metrics with icons" |
| Flexbox mini-layout | "Horizontal icon + label row" |
| SVG inline icon | "Checkmark icon next to approval text" |
| Data-driven HTML | "Dynamic text with variable status colour" |
| HtmlText debugging | "Why does my HtmlText show raw tags?" |
| Gallery cell formatting | "Rich formatted column in a gallery" |
| Workflow/timeline replication from screenshot | "Replicate this approval workflow panel exactly" |
| Typography-accurate read-only region | "Match this section title and body typography 1:1" |

---

## Core Knowledge

### Control Identity

| Version | TypeId | Notes |
|---------|--------|-------|
| Classic | `HTMLText` | Unversioned, legacy |
| Classic v0.0.45 | `HtmlText@0.0.45` | **Preferred** — explicit version pin |
| Modern | `HtmlViewer@2.1.0` | Modern control, same capabilities |

### Key Properties

| Property | Type | Purpose |
|----------|------|---------|
| `HtmlText` | `=string` | The HTML markup to render |
| `AutoHeight` | `=boolean` | Auto-grow to fit content |
| `PaddingLeft` | `=number` | Left padding in px |
| `PaddingTop` | `=number` | Top padding in px |

### Critical Constraints

1. **Display-only** — No `OnSelect`, `OnChange`, or any interaction events.
2. **No `<a>` links** — Renders visually but tap does nothing. Use `Button` + `Launch()`.
3. **No `<script>`** — Stripped by renderer.
4. **No CSS animations** — Canvas Apps does not render `@keyframes` or `transition`.
5. **No `position: absolute/fixed`** — Layout only via `display:flex` or `display:block`.
6. **No `@font-face`** — Use app-level fonts only.
7. **SVG colours must be strings** — Use `#FF0000` not Power Fx `RGBA(255,0,0,1)`.
8. **No `<iframe>`, `<form>`, `<input>`, `<button>`** — Cannot process user input.
9. **Use HTML for display, not identity lookup** — If a region needs real person
   data, pair HTML with `Office365Users`-backed data outside or around the HTML.

---

## Supported HTML/CSS Reference

### HTML Elements

| Element | Support | Notes |
|---------|---------|-------|
| `<div>`, `<span>` | ✅ | Core layout containers |
| `<b>`, `<strong>` | ✅ | Bold |
| `<i>`, `<em>` | ✅ | Italic |
| `<u>` | ✅ | Underline |
| `<s>`, `<strike>` | ✅ | Strikethrough |
| `<br>` | ✅ | Line break |
| `<p>` | ✅ | Paragraph |
| `<ul>`, `<ol>`, `<li>` | ✅ | Lists |
| `<table>`, `<tr>`, `<td>` | ✅ | Basic tables |
| `<h1>`–`<h6>` | ✅ | Headings |
| `<svg>` | ✅ | Inline SVG icons |
| `<font>` | ✅ | Legacy but works |
| `<img>` | ⚠️ | May not render reliably |
| `<a>` | ⚠️ | Visual only, no interaction |
| `<script>` | ❌ | Stripped |
| `<iframe>` | ❌ | Not supported |
| `<form>`, `<input>` | ❌ | Not interactive |

### CSS Properties

| Property | Support | Notes |
|----------|---------|-------|
| `color` | ✅ | Text colour |
| `background` / `background-color` | ✅ | Background fill |
| `background: linear-gradient(...)` | ✅ | Gradients |
| `font-size`, `font-family`, `font-weight` | ✅ | Typography |
| `text-align`, `text-decoration` | ✅ | Text layout |
| `padding`, `margin` | ✅ | Spacing |
| `border`, `border-radius` | ✅ | Borders and corners |
| `display: flex` | ✅ | Flexbox layout |
| `align-items`, `justify-content`, `gap` | ✅ | Flexbox alignment |
| `display: block`, `display: inline-block` | ✅ | Block layout |
| `width`, `height`, `min-height` | ✅ | Sizing |
| `overflow: hidden` | ✅ | Clip overflow |
| `line-height` | ✅ | Line spacing |
| `box-shadow` | ✅ | Shadow |
| `position: absolute/fixed` | ❌ | Not supported |
| `display: grid` | ❌ | Not supported |
| `animation`, `transition` | ❌ | Not supported |
| `@font-face` | ❌ | Use app-level fonts |
| `z-index` | ❌ | Not supported |

---

## Procedure: Design → Generate → Validate

### Step 1: Understand the Requirement

Ask or infer:
- **What visual?** Banner, badge, card, alert, formatted text, icon row, table
- **Static or dynamic?** Hardcoded content vs Power Fx `&` concatenation
- **Where placed?** Header, footer, sidebar, gallery cell, inline
- **IOI brand?** Navy `#003366`, white `#FFFFFF`, accent `#DC2626` (red), `#16A34A` (green)
- **Screenshot supplied?** If yes, extract exact visual structure first:
  - major rows/columns
  - font sizes
  - line heights
  - spacing and padding
  - workflow step layout
  - people/profile presentation cues

### Step 2: Design the HTML

Follow this mental model:

```
┌─ Outer div (full width, padding, background, border-radius, flex/col)
│  ├─ Row 1: icon + title (flex row, gap, align-items:center)
│  ├─ Row 2: body text (block, formatted with <b>, <span>)
│  └─ Row 3: footer / metadata (flex row, smaller font)
```

**Design rules:**
- Always wrap in a root `<div>` with explicit `style` on it.
- Use `display:flex` + `align-items:center` + `gap` for horizontal layouts.
- Use `display:flex` + `flex-direction:column` + `gap` for vertical stacking.
- Use `box-sizing:border-box` if including padding and border together.
- Set `font-family` on the root div to avoid inheriting default Canvas App font.
- Use `border-radius` for modern card aesthetics (6–12px).
- Use `box-shadow` for depth: `0 1px 3px rgba(0,0,0,0.08)`.
- For screenshot replication, prefer exact pixel font sizes and spacing values
  over approximate semantic sizing.
- Replicate first. Redesign only if the caller explicitly asks for improvement.

### Step 3: Generate the .pa.yaml Fragment

#### Static HTML

```yaml
MyHtmlBlock:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='...'>...content...</div>"
    AutoHeight: =true
    PaddingLeft: =0
    PaddingTop: =0
```

#### Dynamic HTML (Power Fx concatenation)

```yaml
StatusBanner:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='padding:10px 14px;border-radius:8px;background:" & If(ThisItem.Status = "Approved", "#F0FDF4", "#FEF2F2") & ";color:" & If(ThisItem.Status = "Approved", "#166534", "#991B1B") & ";font-family:Lato;font-size:13px;'>" & ThisItem.Status & "</div>"
    AutoHeight: =true
```

#### Multi-line (YAML block scalar)

```yaml
RichContent:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: |-
      ="<div style='font-family:Lato;font-size:14px;color:#1F2937;'>
        <div style='display:flex;align-items:center;gap:8px;margin-bottom:8px;'>
          <div style='width:8px;height:8px;border-radius:50%;background:#16A34A;'></div>
          <b>Approved</b>
        </div>
        <p style='margin:0;color:#6B7280;font-size:12px;'>Reviewed by John on 14 Jun 2026</p>
      </div>"
    AutoHeight: =true
```

### Step 4: Validate

| Check | Pass? |
|-------|-------|
| No `<a>` tags used for interaction | ☐ |
| No `<script>`, `<iframe>`, `<form>` | ☐ |
| SVG colours are string literals (`#hex`) | ☐ |
| HTML attribute quotes use `'` (single) | ☐ |
| Power Fx strings use `"` (double) | ☐ |
| Dynamic values concatenated with `&` | ☐ |
| `AutoHeight = true` if content may vary | ☐ |
| `font-family` set on root div | ☐ |
| No RGBA() inside HTML string | ☐ |
| No CSS animations or transitions | ☐ |
| Screenshot typography matched as closely as possible | ☐ |
| Any Canvas rendering limitation explicitly documented | ☐ |

---

## People And Workflow Rules

- If the UI must show people, approvers, requestors, or profile metadata, use
  `Office365Users` or existing people-backed data to supply the content.
- Use `HTML Text` for workflow, timeline, status, and rich formatted read-only
  regions when native controls cannot reproduce the screenshot closely enough.
- Do not hide primary interaction inside HTML. Keep actions in native Canvas
  controls next to the HTML region.

---

## Pattern Library

### Pattern 1: Brand Badge Header

```yaml
BrandBadge:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='height:30px;display:flex;align-items:center;gap:8px;font-family:Lato;'><div style='width:30px;height:30px;border-radius:7px;background:#003366;color:#ffffff;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;'>IOI</div><div style='color:#003366;font-size:12px;font-weight:700;'>Acidchem</div></div>"
    AutoHeight: =true
```

### Pattern 2: Status Badge (pill)

```yaml
StatusBadge:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:inline-flex;align-items:center;gap:6px;padding:4px 10px;border-radius:999px;background:" & If(ThisItem.Status="Approved","#DCFCE7","#FEE2E2") & ";font-family:Lato;font-size:12px;font-weight:600;color:" & If(ThisItem.Status="Approved","#166534","#991B1B") & ";'>" & If(ThisItem.Status="Approved","✓ Approved","✗ Rejected") & "</div>"
    AutoHeight: =true
```

### Pattern 3: Alert / Warning Banner

```yaml
AlertBanner:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='padding:12px 16px;border-radius:8px;background:linear-gradient(90deg,#7F1D1D,#DC2626);color:#ffffff;font-family:Lato;font-size:13px;font-weight:600;display:flex;align-items:center;gap:10px;'><span style='font-size:18px;'>⚠</span> MANUAL OVERRIDE ACTIVE — BCP controls enabled.</div>"
    AutoHeight: =true
```

### Pattern 4: KPI Card

```yaml
KpiCard:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: |-
      ="<div style='padding:16px;border-radius:10px;background:#ffffff;border:1px solid #E5E7EB;font-family:Lato;'>
        <div style='font-size:12px;color:#9CA3AF;font-weight:500;margin-bottom:4px;'>PENDING APPROVALS</div>
        <div style='font-size:28px;font-weight:700;color:#003366;line-height:1;'>" & CountIf(MainDB_IT, Status.Value="Pending") & "</div>
        <div style='font-size:11px;color:#6B7280;margin-top:6px;'>↑ 12% from last week</div>
      </div>"
    AutoHeight: =true
```

### Pattern 5: Horizontal Icon Row

```yaml
IconRow:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:flex;align-items:center;gap:12px;font-family:Lato;font-size:13px;color:#374151;'><svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='#003366' stroke-width='2'><path d='M9 11l3 3L22 4'/><path d='M21 12v7a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h11'/></svg><span>Verified by system</span></div>"
    AutoHeight: =true
```

### Pattern 6: Data Table (inline HTML)

```yaml
MiniTable:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: |-
      ="<table style='width:100%;font-family:Lato;font-size:12px;border-collapse:collapse;'>
        <tr style='background:#F9FAFB;'>
          <th style='text-align:left;padding:6px 8px;color:#6B7280;font-weight:600;border-bottom:1px solid #E5E7EB;'>Field</th>
          <th style='text-align:left;padding:6px 8px;color:#6B7280;font-weight:600;border-bottom:1px solid #E5E7EB;'>Value</th>
        </tr>
        <tr><td style='padding:6px 8px;border-bottom:1px solid #F3F4F6;'>Department</td><td style='padding:6px 8px;border-bottom:1px solid #F3F4F6;font-weight:600;'>" & ThisItem.Dept & "</td></tr>
        <tr><td style='padding:6px 8px;border-bottom:1px solid #F3F4F6;'>Requested By</td><td style='padding:6px 8px;border-bottom:1px solid #F3F4F6;font-weight:600;'>" & ThisItem.RequestedBy & "</td></tr>
      </table>"
    AutoHeight: =true
```

### Pattern 7: Progress Bar

```yaml
ProgressBar:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='font-family:Lato;'><div style='font-size:11px;color:#6B7280;margin-bottom:4px;'>Completion: " & Round(ThisItem.Progress * 100, 0) & "%</div><div style='height:8px;background:#E5E7EB;border-radius:999px;overflow:hidden;'><div style='height:100%;width:" & ThisItem.Progress * 100 & "%;background:#003366;border-radius:999px;transition:none;'></div></div></div>"
    AutoHeight: =true
```

---

## Common HTML Templates

### Gradient Badge

```html
<div style='display:inline-flex;padding:4px 12px;border-radius:999px;background:linear-gradient(135deg,#003366,#004D99);color:#ffffff;font-family:Lato;font-size:11px;font-weight:700;letter-spacing:0.5px;text-transform:uppercase;'>APPROVED</div>
```

### Notification Dot (with text)

```html
<div style='display:flex;align-items:center;gap:8px;font-family:Lato;font-size:13px;'>
  <div style='width:8px;height:8px;border-radius:50%;background:#DC2626;flex-shrink:0;'></div>
  <span>3 items require attention</span>
</div>
```

### Loading Spinner (static SVG)

```html
<svg width='24' height='24' viewBox='0 0 24 24' fill='none' stroke='#003366' stroke-width='3' stroke-linecap='round' style='animation:spin 1s linear infinite;'>
  <path d='M12 2a10 10 0 019.95 9'/>
</svg>
```

> **Note:** The `animation:spin` CSS above will NOT work in Canvas Apps — it is shown only for web contexts. In Canvas Apps, use a static SVG icon or omit the spinner.

---

## SVG Quick Reference

Embed SVG directly inside the HtmlText string. Use string-literal colours only.

### Checkmark

```html
<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='#16A34A' stroke-width='3' stroke-linecap='round'><path d='M20 6L9 17l-5-5'/></svg>
```

### Warning Triangle

```html
<svg width='16' height='16' viewBox='0 0 24 24' fill='#F59E0B' stroke='#D97706' stroke-width='1'><path d='M12 2L1 21h22L12 2zm0 4l7.53 13H4.47L12 6z'/><path d='M12 10v4m0 4h.01' stroke='#D97706' stroke-width='2' fill='none'/></svg>
```

### Info Circle

```html
<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='#3B82F6' stroke-width='2'><circle cx='12' cy='12' r='10'/><path d='M12 16v-4m0-4h.01'/></svg>
```

### Close / X

```html
<svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='#6B7280' stroke-width='2' stroke-linecap='round'><path d='M18 6L6 18M6 6l12 12'/></svg>
```

---

## IOI Brand Colour Palette

| Colour | Hex | Usage |
|--------|-----|-------|
| IOI Navy | `#003366` | Primary brand, headers, badges |
| White | `#FFFFFF` | Text on dark backgrounds |
| Dark Text | `#1F2937` | Body text |
| Muted Text | `#6B7280` | Secondary / metadata |
| Light Gray | `#F9FAFB` | Card backgrounds |
| Border | `#E5E7EB` | Dividers, card borders |
| Success Green | `#16A34A` | Approved, confirmed |
| Success BG | `#DCFCE7` | Light green background |
| Error Red | `#DC2626` | Rejected, critical alerts |
| Error BG | `#FEE2E2` | Light red background |
| Warning Amber | `#F59E0B` | Caution, in-progress |
| Info Blue | `#3B82F6` | Informational |

---

## Debugging Checklist

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| Raw HTML tags visible | Missing `=` prefix on string | Change `"..."` to `="..."` |
| Empty / blank control | `HtmlText` property not set or `Visible = false` | Check property binding |
| Content clipped | `AutoHeight = false` with too-small `Height` | Set `AutoHeight = true` |
| Flex layout not working | Using `display:flex` on `<span>` | Use `<div>` as flex container |
| Colours in SVG not showing | Using `RGBA()` inside HTML string | Use `#hex` string literals |
| `<a>` tag renders but not clickable | Expected — HtmlText is display-only | Use `Button` + `Launch()` |
| Font not applying | `@font-face` in inline style | Use app-level font setting |
| Text wrapping oddly | Missing `word-wrap: break-word` | Add to container div |

---

## Related Skills

| Skill | When to pair |
|-------|-------------|
| [`canvas-apps-ui-gen`](./canvas-apps-ui-gen/SKILL.md) | Full screen YAML generation |
| [`pa-yaml-reference`](./pa-yaml-reference/SKILL.md) | .pa.yaml schema compliance |

---

## Knowledge Reference

For the full HTMLText control knowledge base, see: [`docs/power-apps-htmltext-control-knowledge.md`](../../../docs/power-apps-htmltext-control-knowledge.md)
