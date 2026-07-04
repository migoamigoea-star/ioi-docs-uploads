---
description: "[DEPRECATED] Canvas HTML beautification. Use canvas-pa-yaml.instructions.md (Section B) instead."
applyTo: "**/*.pa.yaml"
deprecated: true
supersededBy: canvas-pa-yaml.instructions.md
---

> ⚠️ **DEPRECATED** — This file has been consolidated into `.github/instructions/canvas-pa-yaml.instructions.md` (Section B: HtmlViewer Beautification). See that file for all HtmlText/HtmlViewer rules.
> Do not create new references to this file. Update existing cross-references to point to `canvas-pa-yaml.instructions.md`.

---

# Canvas HTML Beautification Pipeline

> 🆕 **Cross-Reference**: `design/IOI-CANVAS-SCREEN-SPEC.md` is the mandatory Screen Requirement Spec. Section 25 (HtmlViewer Best Practices) defines when HtmlViewer is approved, property setup rules, CSS mapping, and anti-patterns. All HtmlViewer usage in Canvas screens MUST follow Section 25.

Automatically enhance Canvas App screen sections with rich HTML rendering instead of plain Labels.

---

## When to Upgrade a Section to HtmlText

| If the section has…               | Upgrade to HtmlText? | Why                                   |
| --------------------------------- | -------------------- | ------------------------------------- |
| Single-colour, single-weight text | ❌ Keep Label        | Label is lighter                      |
| Mixed bold + normal in one line   | ✅ HtmlText          | Label cannot do inline formatting     |
| Status with colour-coded text     | ✅ HtmlText          | `<span style='color:...'>`            |
| Badge / pill with icon            | ✅ HtmlText          | Flex layout + SVG inline              |
| Alert / warning bar               | ✅ HtmlText          | Background + border + icon            |
| KPI number card                   | ✅ HtmlText          | Large number + label + optional delta |
| Data row with field label + value | ✅ HtmlText          | Two-column flex layout                |
| Branded header strip              | ✅ HtmlText          | Logo badge + department name          |
| Simple heading or divider         | ❌ Keep Label        | Overhead not justified                |

---

## Beautification Patterns (ordered by placement)

### 1. Screen Header — Branded Strip

Replace plain header Labels with an inline flex row:

```yaml
HeaderStrip:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:flex;align-items:center;gap:10px;font-family:Lato;'><div style='width:32px;height:32px;border-radius:8px;background:#003366;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;'>IOI</div><div><div style='font-size:15px;font-weight:700;color:#003366;'>" & ThisItem.FormTitle & "</div><div style='font-size:11px;color:#6B7280;'>Form Code: " & ThisItem.FormCode & "</div></div></div>"
    AutoHeight: =true
```

### 2. Status / Workflow Badge

Replace coloured Label + icon with a pill badge:

```yaml
StatusBadge:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:999px;font-family:Lato;font-size:12px;font-weight:600;background:" & Switch(ThisItem.Status.Value, "Approved", "#DCFCE7", "Pending", "#FEF3C7", "Rejected", "#FEE2E2", "#F3F4F6") & ";color:" & Switch(ThisItem.Status.Value, "Approved", "#166534", "Pending", "#92400E", "Rejected", "#991B1B", "#374151") & ";'>" & Switch(ThisItem.Status.Value, "Approved", "✓ Approved", "Pending", "◷ Pending", "Rejected", "✗ Rejected", ThisItem.Status.Value) & "</div>"
    AutoHeight: =true
```

### 3. Alert / Banner Bar

Replace a coloured Rectangle + Label combo:

```yaml
AlertBanner:
  Control: HtmlText@0.0.45
  Properties:
    Visible: =varEmergencyMode
    HtmlText: ="<div style='padding:12px 16px;border-radius:8px;background:linear-gradient(90deg,#7F1D1D,#DC2626);color:#fff;font-family:Lato;font-size:13px;font-weight:600;display:flex;align-items:center;gap:10px;'><span style='font-size:18px;'>⚠</span> MANUAL OVERRIDE ACTIVE — BCP controls enabled.</div>"
    AutoHeight: =true
```

### 4. KPI / Metric Card

Replace stacked Labels for numbers:

```yaml
KpiPending:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='padding:14px;border-radius:10px;background:#fff;border:1px solid #E5E7EB;font-family:Lato;'><div style='font-size:11px;color:#9CA3AF;font-weight:500;text-transform:uppercase;letter-spacing:0.5px;'>PENDING APPROVALS</div><div style='font-size:26px;font-weight:700;color:#003366;margin-top:4px;'>" & CountIf(MainDB_IT, Status.Value="Pending") & "</div></div>"
    AutoHeight: =true
```

### 5. Field Display Row (label + value)

Replace side-by-side Labels in detail views:

```yaml
FieldRow:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:flex;justify-content:space-between;align-items:center;font-family:Lato;font-size:13px;padding:6px 0;border-bottom:1px solid #F3F4F6;'><span style='color:#6B7280;'>Requested By</span><span style='color:#111827;font-weight:600;'>" & ThisItem.RequestedBy & "</span></div>"
    AutoHeight: =true
```

### 6. Inline SVG Icon + Label Row

Replace Icon control + Label:

```yaml
VerifiedRow:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:flex;align-items:center;gap:8px;font-family:Lato;font-size:13px;color:#374151;'><svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='#16A34A' stroke-width='3' stroke-linecap='round'><path d='M20 6L9 17l-5-5'/></svg><span>Verified by system</span></div>"
    AutoHeight: =true
```

### 7. Section Divider with Title

Replace a thin Rectangle + Label:

```yaml
SectionDivider:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:flex;align-items:center;gap:10px;font-family:Lato;'><div style='flex:1;height:1px;background:#E5E7EB;'></div><span style='font-size:11px;color:#9CA3AF;font-weight:600;text-transform:uppercase;letter-spacing:0.5px;'>Details</span><div style='flex:1;height:1px;background:#E5E7EB;'></div></div>"
    AutoHeight: =true
```

---

## IOI Brand Tokens (use these hex values)

| Token     | Hex       | Use                            |
| --------- | --------- | ------------------------------ |
| Navy      | `#003366` | Headers, badges, primary text  |
| White     | `#FFFFFF` | Text on navy, card backgrounds |
| Body Text | `#1F2937` | Primary paragraph text         |
| Muted     | `#6B7280` | Labels, metadata, secondary    |
| Subtle    | `#9CA3AF` | Disabled, hints                |
| Border    | `#E5E7EB` | Dividers, card borders         |
| Surface   | `#F9FAFB` | Alternate row bg, cards        |
| Green     | `#16A34A` | Approved, success, verified    |
| Green BG  | `#DCFCE7` | Success badge background       |
| Amber     | `#F59E0B` | Pending, caution               |
| Amber BG  | `#FEF3C7` | Pending badge background       |
| Red       | `#DC2626` | Rejected, critical             |
| Red BG    | `#FEE2E2` | Rejected badge background      |

**Font:** Always set `font-family:Lato` on the root `<div>`.

---

## Rules

1. **Display-only** — HtmlText has no `OnSelect`. Never put clickable `<a>` tags in it. Use a transparent `Button` overlay for taps.
2. **Single quotes in HTML** — HTML attribute values must use `'`. Power Fx strings use `"`.
3. **SVG colours are strings** — Use `#16A34A` inside SVG `fill`/`stroke`, never `RGBA()`.
4. **Always `AutoHeight: =true`** — Let content determine height. Manual height clips.
5. **Wrap in root `<div>`** — Every HtmlText string starts with `<div style='...'>` containing `font-family`.
6. **Don't overuse** — Simple single-style text stays as `Label`. HtmlText adds rendering cost. Reserve for inline formatting, badges, alerts, icons, and structured layouts.
7. **Dynamic values with `&`** — Concatenate data: `"...text..." & ThisItem.Field & "...more..."`.
8. **`|-` for multi-line** — Use YAML block scalar for long HTML blocks instead of one giant line.
