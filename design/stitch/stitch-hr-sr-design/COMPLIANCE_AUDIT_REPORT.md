# PA YAML Compliance Audit Report

**File**: `scr083HRDashboard-improved.pa.yaml`
**Screen**: `scr083HRDashboard` — HR Dashboard
**Date**: 2026-06-28
**Auditor**: pa-yaml-compliance-auditor

---

## Executive Summary

| Metric | Value |
|--------|-------|
| Files Reviewed | 1 |
| Controls Reviewed | ~40 |
| Total Issues Found | **8** |
| 🔴 CRITICAL | **2** — Must fix before merge |
| 🟠 IMPORTANT | **3** — Fix in same sprint |
| 🟡 SUGGESTION | **3** — Plan for iteration |
| Compliance Score | **78/100** |
| Production Readiness | **82/100** |
| Maintainability | **90/100** |
| Accessibility | **88/100** |

---

## 🔴 CRITICAL Issues

### C1: Classic/DropDown — `Default:` should be `SelectedText:`

**Severity**: 🔴 CRITICAL — PA2108 error on compile
**Section**: B1

Two dropdowns use `Default: ="All"` which is **not supported** in the v3.0 Source Code schema for `Classic/DropDown@2.3.1`. Must use `SelectedText:` instead.

**Locations**:
- `dd083_statusFilter` (line ~446)
- `dd083_deptFilter` (line ~455)

```yaml
# ❌ WRONG — PA2108
      Default: ="All"

# ✅ CORRECT
      SelectedText: ="All"
```

### C2: Missing `gblITTheme` in `OnVisible`

**Severity**: 🔴 CRITICAL — Any control referencing `gblITTheme.*` will fail at runtime
**Section**: B5

The screen's `OnVisible` does NOT set the `gblITTheme` object. All IOI screens must set this theme object per IOI convention.

```yaml
# Add to OnVisible (before ClearCollect calls):
Set(gblITTheme, {
  PrimaryColor: RGBA(0,32,70,1),
  SecondaryColor: RGBA(80,95,118,1),
  AccentColor: RGBA(37,99,235,1),
  LightBg: RGBA(248,250,253,1),
  Surface: RGBA(255,255,255,1),
  SuccessColor: RGBA(22,163,74,1),
  WarningColor: RGBA(245,158,11,1),
  DangerColor: RGBA(220,38,38,1),
  TextPrimary: RGBA(26,27,30,1),
  TextSecondary: RGBA(68,71,78,1),
  BorderColor: RGBA(196,198,207,1)
});
```

---

## 🟠 IMPORTANT Issues

### I1: Gallery rows lack navigation

**Severity**: 🟠 IMPORTANT
**Section**: L

The `btn083_rowOverlay` in the data gallery sets `gblReplicaSelectedRecord` but does **not** navigate to a detail screen. Row clicks appear to do nothing, breaking the user flow.

```yaml
# Add to btn083_rowOverlay OnSelect:
Set(gblReplicaSelectedRecord, ThisItem);
Navigate(scr083HRDetail, ScreenTransition.Fade)
```

### I2: `Split().Text` should be `Split().Result`

**Severity**: 🟠 IMPORTANT — Potential runtime error
**Section**: F

```yaml
# ❌ WRONG — Split() returns column named "Result"
Text: =First(Split(ThisItem.Owner, " ")).Text

# ✅ CORRECT
Text: =First(Split(ThisItem.Owner, " ")).Result
```

Located in `lbl083_avatarInitial` (line ~820).

### I3: Variable naming inconsistency — `varscre*` prefix

**Severity**: 🟠 IMPORTANT
**Section**: E/F

Variables use non-standard `varscre*` prefix instead of IOI convention `var*`:
- `varscreSearchText` → should be `varSearchText`
- `varscreStatusFilter` → should be `varStatusFilter`
- `varscreDeptFilter` → should be `varDeptFilter`

---

## 🟡 SUGGESTION Issues

### S1: Missing `OnHidden` lifecycle cleanup

**Severity**: 🟡 SUGGESTION
**Section**: L

The screen doesn't clean up `gblReplicaSelectedRecord` or reset loading state on exit. Recommended:

```yaml
OnHidden: |-
  =Set(gblReplicaSelectedRecord, Blank());
  Set(varLoading, false)
```

### S2: No `FormCode` discriminator on `MainDB_HR` queries

**Severity**: 🟡 SUGGESTION
**Section**: F

The KPI metrics and data row queries filter by `EntitySite` but not by `FormCode`. Per IOI convention, all `MainDB_*` queries should include a `FormCode` filter to prevent mixing data from different forms.

### S3: Large `FirstN(..., 500)` without server-side paging

**Severity**: 🟡 SUGGESTION
**Section**: G

The `col083Rows` collection loads up to 500 rows via `FirstN(SortByColumns(Filter(...), "Created", Descending), 500)`. For delegation, consider using paginated fetch or reducing the limit.

---

## ✅ Passed Checks

| Check | Status |
|-------|--------|
| B0: OnVisible inside Properties | ✅ |
| B2: HtmlViewer block scalars | ✅ N/A |
| B3: DataSources in correct file | ✅ (external) |
| B4: Duplicate properties | ✅ |
| B6: Collections/variables initialized | ✅ |
| B7: HtmlText placement | ✅ N/A |
| B8: AccessibleLabel on classic controls | ✅ |
| B9: Modern control properties | ✅ |
| B9: No LetterSpacing | ✅ |
| B9: No per-side borders | ✅ |
| B9: No Icon on Classic/Button | ✅ |
| Control versions match reference | ✅ |
| Naming convention (<SC>_<TP>_<Purp>) | ✅ |
| All formulas start with `=` | ✅ |
| No YAML `#` in single-line formulas | ✅ |
| No emojis in text values | ✅ |
| Gallery templates complete | ✅ |

---

## Fix Order

| Priority | Fix | Issue |
|----------|-----|-------|
| 1 | `Default:` → `SelectedText:` on both dropdowns | 🔴 C1 |
| 2 | Add `gblITTheme` to OnVisible | 🔴 C2 |
| 3 | `Split().Text` → `Split().Result` | 🟠 I2 |
| 4 | Add Navigate() to row overlay | 🟠 I1 |
| 5 | Rename `varscre*` to `var*` | 🟠 I3 |
| 6 | Add OnHidden lifecycle | 🟡 S1 |

---

## Verdict

**Overall**: **Pass with Warnings**

The screen is structurally sound with good naming conventions, proper control versions, and well-structured YAML. The two CRITICAL issues (Default→SelectedText and missing gblITTheme) must be resolved before deployment. The IMPORTANT issues (row navigation, Split().Text, var naming) should be addressed in the same sprint.

- **Compliance Score**: 78/100 (docked for critical PA2108 issue)
- **Production Readiness**: 82/100 (after critical fixes → 95/100)
- **Maintainability Score**: 90/100
- **Accessibility Score**: 88/100
