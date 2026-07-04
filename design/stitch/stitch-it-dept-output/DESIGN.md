<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>IOI M365 Migration — Pilot Form Mockups</title>
<style>
  :root {
    --navy:   #0F2D4E;
    --blue:   #1565C0;
    --sky:    #1E88E5;
    --teal:   #00838F;
    --slate:  #37474F;
    --steel:  #546E7A;
    --mist:   #ECEFF1;
    --ice:    #E3F2FD;
    --fog:    #F4F6F8;
    --white:  #FFFFFF;
    --border: #CFD8DC;
    --green:  #2E7D32;
    --green-l:#E8F5E9;
    --amber:  #E65100;
    --amber-l:#FFF3E0;
    --red:    #C62828;
    --red-l:  #FFEBEE;
    --purple: #4527A0;
    --purple-l:#EDE7F6;
    --text:   #1A2733;
    --sub:    #546E7A;
    --radius: 6px;
    --shadow: 0 1px 4px rgba(0,0,0,.10), 0 0 1px rgba(0,0,0,.06);
    --shadow-lg: 0 4px 16px rgba(0,0,0,.12);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: #DDE3EA;
    color: var(--text);
    font-size: 13px;
    line-height: 1.5;
  }
  /* ─── Page shell ─────────────────────────────── */
  .page-title {
    background: var(--navy);
    color: #fff;
    padding: 18px 32px;
    display: flex;
    align-items: center;
    gap: 14px;
  }
  .page-title .logo {
    width: 36px; height: 36px;
    background: var(--sky);
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 15px; color: #fff; letter-spacing: -1px;
  }
  .page-title h1 { font-size: 16px; font-weight: 600; letter-spacing: .2px; }
  .page-title .sub { font-size: 11px; color: #90A4AE; margin-top: 1px; }
  .pilot-label {
    padding: 12px 32px;
    background: var(--navy);
    border-bottom: 2px solid var(--blue);
    display: flex; gap: 6px;
  }
  .pilot-tab {
    padding: 6px 18px;
    border-radius: 20px;
    font-size: 11px; font-weight: 600; letter-spacing: .4px;
    cursor: pointer; border: none; text-transform: uppercase;
  }
  .pilot-tab.active { background: var(--sky); color: #fff; }
  .pilot-tab.inactive { background: rgba(255,255,255,.08); color: #90A4AE; }
  .screens-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px;
    padding: 28px 32px;
    max-width: 1400px;
    margin: 0 auto;
  }
  .screen-col { display: flex; flex-direction: column; gap: 24px; }
  .screen-label {
    font-size: 10px; font-weight: 700; letter-spacing: 1.2px;
    text-transform: uppercase; color: var(--steel);
    margin-bottom: -8px;
    padding-left: 2px;
  }
  /* ─── App chrome ─────────────────────────────── */
  .app-shell {
    background: var(--white);
    border-radius: 10px;
    overflow: hidden;
    box-shadow: var(--shadow-lg);
    border: 1px solid var(--border);
  }
  .app-bar {
    background: var(--navy);
    padding: 0 16px;
    height: 44px;
    display: flex; align-items: center; gap: 10px;
  }
  .app-bar .app-icon {
    width: 26px; height: 26px;
    background: var(--sky);
    border-radius: 6px;
    display: flex; align-items: center; justify-content: center;
    font-size: 11px; font-weight: 800; color: #fff;
  }
  .app-bar .app-name { color: #fff; font-size: 13px; font-weight: 600; flex: 1; }
  .app-bar .user-chip {
    background: rgba(255,255,255,.12);
    border-radius: 14px;
    padding: 3px 10px 3px 6px;
    color: #CFD8DC;
    font-size: 11px;
    display: flex; align-items: center; gap: 5px;
  }
  .app-bar .user-chip .avatar {
    width: 18px; height: 18px;
    background: var(--teal);
    border-radius: 50%;
    font-size: 9px; color: #fff; font-weight: 700;
    display: flex; align-items: center; justify-content: center;
  }
  .app-content { background: var(--fog); }
  /* ─── Sidebar nav ────────────────────────────── */
  .two-pane { display: flex; min-height: 480px; }
  .sidebar {
    width: 200px; flex-shrink: 0;
    background: #0D2540;
    padding: 12px 0;
    display: flex; flex-direction: column; gap: 1px;
  }
  .nav-item {
    display: flex; align-items: center; gap: 9px;
    padding: 9px 16px;
    font-size: 12px; color: #90A4AE;
    cursor: pointer;
    border-left: 3px solid transparent;
  }
  .nav-item.active {
    background: rgba(30,136,229,.18);
    color: #90CAF9;
    border-left-color: var(--sky);
  }
  .nav-item .dot {
    width: 7px; height: 7px; border-radius: 50%; flex-shrink: 0;
  }
  .main-pane { flex: 1; min-width: 0; overflow: hidden; }
  /* ─── Screen: My Requests (ITSSR) ────────────── */
  .screen-toolbar {
    background: var(--white);
    border-bottom: 1px solid var(--border);
    padding: 10px 16px;
    display: flex; align-items: center; gap: 10px;
  }
  .screen-toolbar h2 { font-size: 14px; font-weight: 700; color: var(--navy); flex: 1; }
  .btn {
    padding: 6px 14px;
    border-radius: var(--radius);
    font-size: 12px; font-weight: 600;
    border: none; cursor: pointer;
    display: inline-flex; align-items: center; gap: 5px;
  }
  .btn-primary { background: var(--sky); color: #fff; }
  .btn-secondary { background: var(--mist); color: var(--slate); border: 1px solid var(--border); }
  .btn-danger { background: var(--red); color: #fff; }
  .btn-success { background: var(--green); color: #fff; }
  .btn-amber { background: var(--amber); color: #fff; }
  .filter-tabs {
    display: flex; gap: 2px; padding: 8px 16px;
    background: var(--white);
    border-bottom: 1px solid var(--border);
  }
  .ftab {
    padding: 4px 12px; border-radius: 20px;
    font-size: 11px; font-weight: 600;
    cursor: pointer; border: none;
  }
  .ftab.on { background: var(--sky); color: #fff; }
  .ftab.off { background: transparent; color: var(--sub); }
  .ticket-list { padding: 12px 16px; display: flex; flex-direction: column; gap: 8px; }
  .ticket-card {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 11px 14px;
    display: flex; align-items: center; gap: 12px;
  }
  .ticket-card:hover { border-color: var(--sky); box-shadow: 0 0 0 2px rgba(30,136,229,.1); }
  .case-no { font-size: 11px; font-weight: 700; color: var(--navy); min-width: 120px; font-family: monospace; }
  .ticket-info { flex: 1; min-width: 0; }
  .ticket-title { font-size: 12px; font-weight: 600; color: var(--text); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .ticket-sub { font-size: 11px; color: var(--sub); margin-top: 2px; }
  .badge {
    padding: 3px 9px; border-radius: 12px;
    font-size: 10px; font-weight: 700; letter-spacing: .3px; white-space: nowrap;
  }
  .badge-blue { background: var(--ice); color: var(--blue); }
  .badge-green { background: var(--green-l); color: var(--green); }
  .badge-amber { background: var(--amber-l); color: var(--amber); }
  .badge-red { background: var(--red-l); color: var(--red); }
  .badge-grey { background: var(--mist); color: var(--steel); }
  .badge-purple { background: var(--purple-l); color: var(--purple); }
  /* ─── Form layout ────────────────────────────── */
  .form-wrap {
    padding: 14px 16px;
    display: flex; flex-direction: column; gap: 0;
    overflow-y: auto; max-height: 480px;
  }
  .form-section {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 8px;
    margin-bottom: 10px;
    overflow: hidden;
  }
  .form-section-hdr {
    background: var(--navy);
    padding: 8px 14px;
    font-size: 11px; font-weight: 700; letter-spacing: .6px;
    color: #90CAF9; text-transform: uppercase;
    display: flex; align-items: center; gap: 8px;
  }
  .form-section-hdr .badge-sm {
    background: var(--sky);
    color: #fff;
    font-size: 9px; font-weight: 700;
    padding: 1px 6px; border-radius: 10px;
  }
  .form-fields { padding: 12px 14px; display: flex; flex-direction: column; gap: 10px; }
  .field-row { display: flex; gap: 12px; }
  .field-group { flex: 1; display: flex; flex-direction: column; gap: 4px; }
  .field-label {
    font-size: 11px; font-weight: 600; color: var(--slate);
    display: flex; align-items: center; gap: 4px;
  }
  .field-label .req { color: var(--red); font-weight: 700; }
  .field-input {
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 6px 10px;
    font-size: 12px; color: var(--text);
    background: var(--white);
    min-height: 30px;
  }
  .field-input.filled { background: var(--fog); color: var(--text); }
  .field-input.select { background: var(--fog); color: var(--sub); font-size: 11px; }
  .field-input.placeholder { color: #B0BEC5; }
  .field-input.multiline { min-height: 52px; font-size: 12px; color: var(--sub); }
  .field-input.focused { border-color: var(--sky); box-shadow: 0 0 0 2px rgba(30,136,229,.15); }
  .conditional-tag {
    font-size: 9px; font-weight: 600; color: var(--teal);
    background: rgba(0,131,143,.1);
    padding: 1px 5px; border-radius: 3px;
    text-transform: uppercase; letter-spacing: .3px;
  }
  /* radio group */
  .radio-row { display: flex; gap: 8px; flex-wrap: wrap; }
  .radio-opt {
    display: flex; align-items: center; gap: 5px;
    padding: 5px 11px;
    border-radius: 20px;
    border: 1px solid var(--border);
    font-size: 11px; cursor: pointer;
    background: var(--white);
  }
  .radio-opt.selected { border-color: var(--sky); background: var(--ice); color: var(--blue); font-weight: 600; }
  .radio-dot { width: 11px; height: 11px; border-radius: 50%; border: 2px solid #90A4AE; }
  .radio-dot.on { border-color: var(--sky); background: var(--sky); }
  /* action bar */
  .action-bar {
    background: var(--white);
    border-top: 1px solid var(--border);
    padding: 10px 16px;
    display: flex; align-items: center; gap: 8px;
  }
  .action-bar .spacer { flex: 1; }
  .status-pill {
    background: var(--ice);
    border: 1px solid #90CAF9;
    color: var(--blue);
    font-size: 10px; font-weight: 700;
    padding: 3px 10px; border-radius: 12px;
    letter-spacing: .3px;
  }
  /* ─── ICAR specific ──────────────────────────── */
  .icar-header {
    background: linear-gradient(135deg, #0F2D4E 60%, #1565C0);
    padding: 14px 16px;
    color: #fff;
    display: flex; gap: 16px; align-items: flex-start;
  }
  .icar-no-block { }
  .icar-no { font-size: 18px; font-weight: 800; letter-spacing: 1px; color: #90CAF9; font-family: monospace; }
  .icar-meta { font-size: 10px; color: #90A4AE; margin-top: 2px; }
  .icar-badges { display: flex; gap: 6px; margin-top: 6px; }
  .icar-info { flex: 1; }
  .icar-field { font-size: 11px; color: #B0BEC5; margin-bottom: 2px; }
  .icar-val { font-size: 12px; color: #fff; font-weight: 600; }
  /* workflow stepper */
  .stepper {
    display: flex;
    padding: 10px 14px;
    background: var(--white);
    border-bottom: 1px solid var(--border);
    gap: 0;
    overflow-x: auto;
  }
  .step {
    display: flex; align-items: center;
    flex-shrink: 0;
  }
  .step-dot {
    width: 24px; height: 24px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 10px; font-weight: 700;
    flex-shrink: 0;
  }
  .step-dot.done { background: var(--green); color: #fff; }
  .step-dot.active { background: var(--sky); color: #fff; box-shadow: 0 0 0 3px rgba(30,136,229,.25); }
  .step-dot.pending { background: var(--mist); color: #90A4AE; border: 2px solid var(--border); }
  .step-label { font-size: 10px; color: var(--sub); margin-left: 5px; white-space: nowrap; }
  .step-label.active { color: var(--sky); font-weight: 700; }
  .step-label.done { color: var(--green); font-weight: 600; }
  .step-arrow {
    width: 28px; height: 1px; background: var(--border);
    margin: 0 4px; flex-shrink: 0;
    position: relative;
  }
  .step-arrow.done-line { background: var(--green); }
  /* repeating table */
  .repeat-table { width: 100%; border-collapse: collapse; font-size: 11px; }
  .repeat-table th {
    background: #0D2540;
    color: #90CAF9;
    padding: 6px 10px;
    text-align: left; font-size: 10px; font-weight: 700; letter-spacing: .4px;
    text-transform: uppercase;
  }
  .repeat-table td {
    padding: 6px 10px;
    border-bottom: 1px solid var(--border);
  }
  .repeat-table tr:nth-child(even) td { background: #F8FAFB; }
  .repeat-table .mini-input {
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 4px 7px;
    font-size: 11px;
    width: 100%;
    background: var(--white);
    color: var(--sub);
  }
  .add-row {
    margin: 8px 14px;
    font-size: 11px; color: var(--sky); font-weight: 600;
    cursor: pointer; display: inline-flex; align-items: center; gap: 4px;
  }
  /* divider */
  .divider { border: none; border-top: 1px solid var(--border); margin: 0 14px; }
  /* info row */
  .info-kv {
    display: flex; gap: 16px; padding: 0 14px 10px;
    flex-wrap: wrap;
  }
  .kv { display: flex; flex-direction: column; gap: 1px; }
  .kv-label { font-size: 10px; color: var(--sub); font-weight: 600; text-transform: uppercase; letter-spacing: .3px; }
  .kv-val { font-size: 12px; color: var(--text); font-weight: 600; }
  /* ─── Annotations ────────────────────────────── */
  .ann-wrap { position: relative; }
  .annotation {
    position: absolute;
    background: #FFF9C4;
    border: 1px solid #F9A825;
    border-radius: 4px;
    padding: 4px 7px;
    font-size: 10px;
    color: #5D4037;
    font-weight: 600;
    white-space: nowrap;
    box-shadow: 0 1px 3px rgba(0,0,0,.12);
    pointer-events: none;
    z-index: 10;
  }
  .ann-line {
    position: absolute;
    border-left: 1px dashed #F9A825;
    pointer-events: none;
    z-index: 9;
  }
  /* ─── Johor approval chain ───────────────────── */
  .approval-chain {
    display: flex; gap: 0; padding: 10px 14px;
    background: var(--white);
    border-bottom: 1px solid var(--border);
  }
  .approval-stage {
    flex: 1;
    display: flex; flex-direction: column; align-items: center;
    gap: 4px; text-align: center;
    position: relative;
  }
  .approval-stage:not(:last-child)::after {
    content: '→';
    position: absolute;
    right: -8px; top: 8px;
    color: var(--border); font-size: 14px;
    z-index: 1;
  }
  .app-circle {
    width: 32px; height: 32px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 11px; font-weight: 700;
  }
  .app-circle.done { background: var(--green); color: #fff; }
  .app-circle.active { background: var(--sky); color: #fff; }
  .app-circle.wait { background: var(--mist); color: #90A4AE; border: 2px solid var(--border); }
  .app-stage-label { font-size: 10px; color: var(--sub); font-weight: 600; }
  .app-stage-name { font-size: 9px; color: #90A4AE; }
  /* ─── Section separator ──────────────────────── */
  .pilot-separator {
    padding: 0 32px;
    display: flex; align-items: center; gap: 16px;
  }
  .pilot-separator::before, .pilot-separator::after {
    content: ''; flex: 1; height: 1px; background: var(--border);
  }
  .pilot-separator span {
    background: var(--white);
    padding: 4px 16px;
    border: 1px solid var(--border);
    border-radius: 20px;
    font-size: 11px; font-weight: 700; color: var(--navy);
    white-space: nowrap;
  }
  /* ─── Legend ─────────────────────────────────── */
  .legend {
    background: var(--white);
    border-top: 1px solid var(--border);
    padding: 10px 32px;
    display: flex; gap: 18px; align-items: center;
    font-size: 11px; color: var(--sub);
  }
  .legend-item { display: flex; align-items: center; gap: 5px; }
  .legend-dot { width: 8px; height: 8px; border-radius: 2px; }
  /* scrollbar */
  ::-webkit-scrollbar { width: 4px; height: 4px; }
  ::-webkit-scrollbar-track { background: transparent; }
  ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }
</style>
</head>
<body>
<!-- ─── Top bar ──────────────────────────────────────────────────── -->
<div class="page-title">
  <div class="logo">IOI</div>
  <div>
    <div class="h1">IOI Oleochemical — M365 Migration Pilot</div>
    <div class="sub">Power Apps Canvas App · SharePoint Lists · Power Automate · Prai/Penang + Johor</div>
  </div>
</div>
<div class="pilot-label">
  <button class="pilot-tab active">Pilot 1 — IT Support & Service Request (ITSSR)</button>
  <button class="pilot-tab inactive">Pilot 2 — SHE ICAR</button>
</div>
<!-- ════════════════════════════════════════════════════════════════ -->
<!--  PILOT 1 — ITSSR                                               -->
<!-- ════════════════════════════════════════════════════════════════ -->
<div class="screens-row">
  <!-- ── Left col: My Requests + New Request ── -->
  <div class="screen-col">
    <div class="screen-label">SCR-IT-01 · My Requests</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon">IT</div>
        <span class="app-name">IOI IT Service Request</span>
        <div class="user-chip"><div class="avatar">AA</div> Ahmad Ali · Penang</div>
      </div>
      <div class="two-pane">
        <div class="sidebar">
          <div class="nav-item active"><div class="dot" style="background:#90CAF9"></div> My Requests</div>
          <div class="nav-item"><div class="dot" style="background:#546E7A"></div> All Tickets</div>
          <div class="nav-item"><div class="dot" style="background:#546E7A"></div> Reports</div>
          <div class="nav-item" style="margin-top:auto;padding-top:20px"><div class="dot" style="background:#546E7A"></div> Settings</div>
        </div>
        <div class="main-pane">
          <div class="screen-toolbar">
            <h2>My Requests</h2>
            <button class="btn btn-primary">+ New Request</button>
          </div>
          <div class="filter-tabs">
            <button class="ftab on">All (12)</button>
            <button class="ftab off">Pending IT (4)</button>
            <button class="ftab off">In Progress (3)</button>
            <button class="ftab off">Completed (5)</button>
            <button class="ftab off">Denied (0)</button>
          </div>
          <div class="ticket-list">
            <div class="ticket-card">
              <div class="case-no">SSR 2026/06/0041</div>
              <div class="ticket-info">
                <div class="ticket-title">SAP S4/HANA — SD-Marketing module login issue</div>
                <div class="ticket-sub">SOFTWARE/APPLICATION · 18 Jun 2026 · IT: Lim Kai</div>
              </div>
              <span class="badge badge-amber">⏳ Notified</span>
            </div>
            <div class="ticket-card">
              <div class="case-no">SSR 2026/06/0038</div>
              <div class="ticket-info">
                <div class="ticket-title">Laptop keyboard not responding after update</div>
                <div class="ticket-sub">HARDWARE · LAPTOP · 15 Jun 2026</div>
              </div>
              <span class="badge badge-green">✓ Accepted</span>
            </div>
            <div class="ticket-card" style="border-color:#1E88E5;box-shadow:0 0 0 2px rgba(30,136,229,.12)">
              <div class="case-no">SSR 2026/06/0052</div>
              <div class="ticket-info">
                <div class="ticket-title">Printer offline — unable to print from workstation</div>
                <div class="ticket-sub">HARDWARE · PRINTER · 21 Jun 2026 · Pending IT response</div>
              </div>
              <span class="badge badge-blue">▷ Submitted</span>
            </div>
            <div class="ticket-card">
              <div class="case-no">SSR 2026/05/0097</div>
              <div class="ticket-info">
                <div class="ticket-title">MS Excel — formula not computing after version upgrade</div>
                <div class="ticket-sub">SOFTWARE/APPLICATION · 30 May 2026 · Closed in 2 days</div>
              </div>
              <span class="badge badge-green">✓ Accepted</span>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="screen-label">SCR-IT-02 · New Request Form</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon">IT</div>
        <span class="app-name">IOI IT Service Request · New Request</span>
        <div class="user-chip"><div class="avatar">AA</div> Ahmad Ali · Penang</div>
      </div>
      <div class="form-wrap" style="max-height:520px">
        <div class="form-section">
          <div class="form-section-hdr">
            <span>01 · Requestor Details</span>
          </div>
          <div class="form-fields">
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Reported By <span class="req">*</span></div>
                <div class="field-input filled">Ahmad Ali (ahmad.ali@ioigroup.com)</div>
              </div>
              <div class="field-group" style="max-width:130px">
                <div class="field-label">Ext No <span class="req">*</span></div>
                <div class="field-input placeholder">e.g. 4221</div>
              </div>
            </div>
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Department <span class="req">*</span></div>
                <div class="field-input select">— Select Department —  ▾</div>
              </div>
              <div class="field-group">
                <div class="field-label">CC (optional)</div>
                <div class="field-input placeholder">Search people…</div>
              </div>
            </div>
          </div>
        </div>
        <div class="form-section">
          <div class="form-section-hdr">
            <span>02 · Request Type</span>
          </div>
          <div class="form-fields">
            <div class="field-group">
              <div class="field-label">Service Type <span class="req">*</span> <span class="conditional-tag">Penang</span></div>
              <div class="radio-row">
                <div class="radio-opt selected"><div class="radio-dot on"></div> SOFTWARE / APPLICATION</div>
                <div class="radio-opt"><div class="radio-dot"></div> HARDWARE</div>
              </div>
            </div>
            <div class="field-group">
              <div class="field-label">Application <span class="req">*</span></div>
              <div class="field-input filled">SAP S4/HANA</div>
            </div>
            <div class="field-group">
              <div class="field-label">SAP Module <span class="req">*</span> <span class="conditional-tag">SAP only</span></div>
              <div class="field-input select">MM-Purchasing  ▾</div>
            </div>
          </div>
        </div>
        <div class="form-section">
          <div class="form-section-hdr">
            <span>03 · Problem Description</span>
          </div>
          <div class="form-fields">
            <div class="field-group">
              <div class="field-label">Problem Description <span class="req">*</span></div>
              <div class="field-input multiline focused">Unable to access Goods Receipt screen in MM-Purchasing. Error: "Authorization object M_MSEG_BWA missing"…</div>
            </div>
            <div class="field-group">
              <div class="field-label">Attachment (optional)</div>
              <div style="border:2px dashed var(--border);border-radius:6px;padding:12px;text-align:center;color:var(--sub);font-size:11px">
                📎 Drag files here or <span style="color:var(--sky);font-weight:600">browse</span>
              </div>
            </div>
          </div>
        </div>
        <div class="action-bar">
          <button class="btn btn-secondary">Cancel</button>
          <div class="spacer"></div>
          <button class="btn btn-secondary">Save Draft</button>
          <button class="btn btn-primary">Submit Request →</button>
        </div>
      </div>
    </div>
  </div>
  <!-- ── Right col: IT Work Screen + Johor Approval ── -->
  <div class="screen-col">
    <div class="screen-label">SCR-IT-04 · IT Work Screen</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon">IT</div>
        <span class="app-name">IOI IT Service Request · IT Resolution</span>
        <div class="user-chip"><div class="avatar">LK</div> Lim Kai Loon · IT Team</div>
      </div>
      <!-- header summary -->
      <div style="background:linear-gradient(135deg,#0F2D4E 60%,#1565C0);padding:12px 16px;color:#fff;display:flex;gap:16px;align-items:flex-start">
        <div>
          <div style="font-family:monospace;font-size:16px;font-weight:800;color:#90CAF9">SSR 2026/06/0052</div>
          <div style="font-size:10px;color:#90A4AE;margin-top:2px">Submitted 21 Jun 2026 · 0 business days open</div>
          <div style="display:flex;gap:6px;margin-top:6px">
            <span class="badge badge-blue">SOFTWARE/APPLICATION</span>
            <span class="badge badge-purple" style="background:#EDE7F6;color:#4527A0">SAP S4/HANA · MM-Purchasing</span>
            <span class="badge" style="background:#E0F2F1;color:#00838F">PENANG</span>
          </div>
        </div>
        <div style="margin-left:auto;text-align:right">
          <div style="font-size:10px;color:#90A4AE">Requestor</div>
          <div style="font-size:12px;color:#fff;font-weight:600">Ahmad Ali</div>
          <div style="font-size:10px;color:#90A4AE;margin-top:4px">Dept · Finance</div>
          <div style="font-size:11px;color:#CFD8DC">Ext 4221</div>
        </div>
      </div>
      <!-- problem -->
      <div style="padding:10px 16px;background:#EBF3FB;border-bottom:1px solid var(--border)">
        <div style="font-size:10px;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.5px;margin-bottom:4px">Problem Description</div>
        <div style="font-size:12px;color:var(--text)">Unable to access Goods Receipt screen in MM-Purchasing. Error: "Authorization object M_MSEG_BWA missing". Issue started after last SAP role refresh on 19 Jun.</div>
      </div>
      <div class="form-wrap" style="max-height:340px">
        <div class="form-section" style="margin-top:10px">
          <div class="form-section-hdr"><span>IT Response</span></div>
          <div class="form-fields">
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Date Started <span class="req">*</span></div>
                <div class="field-input select">21 Jun 2026  📅</div>
              </div>
              <div class="field-group">
                <div class="field-label">Problem Category <span class="req">*</span></div>
                <div class="field-input select">Access Rights  ▾</div>
              </div>
            </div>
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Support Type</div>
                <div class="radio-row">
                  <div class="radio-opt"><div class="radio-dot"></div> On Site</div>
                  <div class="radio-opt"><div class="radio-dot"></div> Phone</div>
                  <div class="radio-opt selected"><div class="radio-dot on"></div> Remote Desktop</div>
                </div>
              </div>
              <div class="field-group" style="max-width:160px">
                <div class="field-label">Classification</div>
                <div class="field-input select">IS1wkd  ▾</div>
              </div>
            </div>
            <div class="field-group">
              <div class="field-label">Solution <span class="req">*</span></div>
              <div class="field-input multiline placeholder">Describe the solution applied…</div>
            </div>
          </div>
        </div>
        <div class="action-bar">
          <div class="status-pill">STATUS: Submitted</div>
          <div class="spacer"></div>
          <button class="btn btn-amber">⏸ Pending</button>
          <button class="btn btn-danger">✕ Reject</button>
          <button class="btn btn-success">✓ Mark Completed</button>
        </div>
      </div>
    </div>
    <div class="screen-label">SCR-IT-05 · Johor New Device Approval Chain</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon">IT</div>
        <span class="app-name">IOI IT Service Request · New Device Approval (Johor)</span>
        <div class="user-chip"><div class="avatar">PC</div> PanCen IT · Johor</div>
      </div>
      <!-- Case header -->
      <div style="background:#0F2D4E;padding:10px 16px;color:#fff;display:flex;align-items:center;gap:16px">
        <div>
          <span style="font-family:monospace;font-size:14px;font-weight:800;color:#90CAF9">SSR 2026/06/0047</span>
          <span style="margin-left:10px" class="badge badge-blue">NEW REQUEST DESKTOP/LAPTOP</span>
          <span style="margin-left:6px" class="badge" style="background:#E0F2F1;color:#00838F">JOHOR</span>
        </div>
        <div style="margin-left:auto;font-size:10px;color:#90A4AE">COO Approval Required: <strong style="color:#FFF9C4">YES</strong></div>
      </div>
      <!-- Approval stepper -->
      <div class="approval-chain">
        <div class="approval-stage">
          <div class="app-circle done">✓</div>
          <div class="app-stage-label" style="color:var(--green)">IT HW Verify</div>
          <div class="app-stage-name">HWJ Team · Done</div>
        </div>
        <div class="approval-stage">
          <div class="app-circle active">2</div>
          <div class="app-stage-label" style="color:var(--sky)">IT Manager</div>
          <div class="app-stage-name">PanCenM · Reviewing</div>
        </div>
        <div class="approval-stage">
          <div class="app-circle wait">3</div>
          <div class="app-stage-label">COO</div>
          <div class="app-stage-name">PanCen_COO · Waiting</div>
        </div>
        <div class="approval-stage">
          <div class="app-circle wait">4</div>
          <div class="app-stage-label">IT Procurement</div>
          <div class="app-stage-name">HWJ · Pending</div>
        </div>
      </div>
      <div class="form-wrap" style="max-height:240px">
        <div class="form-section" style="margin-top:0">
          <div class="form-section-hdr"><span>Stage 2 · IT Manager Review</span><span class="badge-sm">Current Stage</span></div>
          <div class="form-fields">
            <div class="info-kv" style="padding:0;margin-bottom:8px">
              <div class="kv"><div class="kv-label">Device Requested</div><div class="kv-val">Laptop (CHANGE)</div></div>
              <div class="kv"><div class="kv-label">IT HW Comment</div><div class="kv-val">Verified — unit available in store</div></div>
              <div class="kv"><div class="kv-label">IT HW Verified</div><div class="kv-val">20 Jun 2026</div></div>
            </div>
            <div class="field-group">
              <div class="field-label">Manager Comment (required on Reject)</div>
              <div class="field-input placeholder">Add comment before rejecting…</div>
            </div>
          </div>
        </div>
        <div class="action-bar">
          <div class="status-pill">Verified2 → awaiting IT Mgr</div>
          <div class="spacer"></div>
          <button class="btn btn-danger">✕ Reject</button>
          <button class="btn btn-success">✓ Approve → COO</button>
        </div>
      </div>
    </div>
    <div class="screen-label">SCR-IT-06 · Requestor Acceptance + Rating</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon">IT</div>
        <span class="app-name">IOI IT Service Request · Accept Resolution</span>
        <div class="user-chip"><div class="avatar">AA</div> Ahmad Ali</div>
      </div>
      <div class="form-wrap" style="max-height:220px">
        <div style="padding:12px 16px;background:#E8F5E9;border-bottom:1px solid #C8E6C9;display:flex;align-items:flex-start;gap:10px">
          <span style="font-size:20px">✅</span>
          <div>
            <div style="font-size:12px;font-weight:700;color:var(--green)">IT has resolved your request — SSR 2026/06/0041</div>
            <div style="font-size:11px;color:var(--sub);margin-top:2px">Solution: Authorisation object M_MSEG_BWA added to your SAP role. Access restored. Please verify and accept or reject below.</div>
          </div>
        </div>
        <div class="form-section" style="margin:10px">
          <div class="form-section-hdr"><span>Your Feedback</span></div>
          <div class="form-fields">
            <div class="field-group">
              <div class="field-label">Satisfaction Rating <span class="req">*</span> <span style="font-size:10px;color:var(--sub)">(0 = Poor, 10 = Excellent)</span></div>
              <div style="display:flex;align-items:center;gap:10px">
                <input type="range" min="0" max="10" value="9" style="flex:1;accent-color:var(--sky)">
                <span style="font-size:22px;font-weight:800;color:var(--sky);min-width:28px">9</span>
              </div>
              <div style="font-size:10px;color:var(--sub)">Rating ≥ 8: comment optional · Rating &lt; 8: comment required (min 25 chars)</div>
            </div>
          </div>
        </div>
        <div class="action-bar" style="padding:8px 16px">
          <div class="spacer"></div>
          <button class="btn btn-danger">✕ Reject — Needs Rework</button>
          <button class="btn btn-success">✓ Accept &amp; Close</button>
        </div>
      </div>
    </div>
  </div>
</div>
<!-- ════════════════════════════════════════════════════════════════ -->
<!--  PILOT 2 — SHE ICAR                                           -->
<!-- ════════════════════════════════════════════════════════════════ -->
<div style="margin:12px 0">
  <div class="pilot-label">
    <button class="pilot-tab inactive">Pilot 1 — IT Support & Service Request (ITSSR)</button>
    <button class="pilot-tab active">Pilot 2 — SHE Internal Corrective Action Request (ICAR)</button>
  </div>
</div>
<div class="screens-row">
  <!-- ── Left col: New ICAR + Workflow ── -->
  <div class="screen-col">
    <div class="screen-label">SCR-SHE-02 · New ICAR Form</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon" style="background:#00838F">SHE</div>
        <span class="app-name">IOI SHE ICAR · New Corrective Action Request</span>
        <div class="user-chip"><div class="avatar" style="background:#00838F">SH</div> SHE Admin · Penang</div>
      </div>
      <div class="form-wrap" style="max-height:580px">
        <div class="form-section">
          <div class="form-section-hdr" style="background:#004D40">
            <span>01 · ICAR Details</span>
          </div>
          <div class="form-fields">
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Division <span class="req">*</span></div>
                <div class="field-input select">IOI ACIDCHEM SDN BHD  ▾</div>
              </div>
              <div class="field-group" style="max-width:160px">
                <div class="field-label">Category <span class="req">*</span></div>
                <div class="field-input select">Safety  ▾</div>
              </div>
            </div>
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Initiator (SHE) <span class="req">*</span></div>
                <div class="field-input filled">Rosli Hamdan (rosli@ioigroup.com)</div>
              </div>
              <div class="field-group">
                <div class="field-label">Initiator ID</div>
                <div class="field-input filled">SHE-001</div>
              </div>
            </div>
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Recipient (Responsible Person) <span class="req">*</span></div>
                <div class="field-input placeholder">Search person in dept…</div>
              </div>
              <div class="field-group">
                <div class="field-label">CC <span class="req">*</span></div>
                <div class="field-input placeholder">Search people…</div>
              </div>
            </div>
            <div class="field-row">
              <div class="field-group" style="max-width:200px">
                <div class="field-label">Due Date <span class="req">*</span></div>
                <div class="field-input select">05 Jul 2026  📅</div>
              </div>
              <div class="field-group">
                <div class="field-label">SHE Committee Finding? <span class="req">*</span></div>
                <div class="radio-row">
                  <div class="radio-opt selected"><div class="radio-dot on"></div> Yes</div>
                  <div class="radio-opt"><div class="radio-dot"></div> No</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="form-section">
          <div class="form-section-hdr" style="background:#004D40">
            <span>02 · Finding Description</span>
          </div>
          <div class="form-fields">
            <div class="field-group">
              <div class="field-label">Problem Description <span class="req">*</span></div>
              <div class="field-input multiline focused">During SHE inspection on 20 Jun 2026 at Tank Farm Area B, PPE non-compliance observed — 3 operators working without safety glasses and chemical-resistant gloves. Risk of eye and skin exposure to oleic acid vapors…</div>
            </div>
            <div class="field-group">
              <div class="field-label">Supporting Evidence (photos / inspection sheet)</div>
              <div style="border:2px dashed #80CBC4;border-radius:6px;padding:10px;text-align:center;font-size:11px;color:var(--sub);background:#E0F2F1">
                📸 2 files attached: inspection_photo_01.jpg, checklist_B20_Jun.pdf
              </div>
            </div>
          </div>
        </div>
        <div class="action-bar">
          <button class="btn btn-secondary">Cancel</button>
          <div class="spacer"></div>
          <span style="font-size:10px;color:var(--sub)">ICARNo generated on Send</span>
          <button class="btn" style="background:#00838F;color:#fff">Send Request →</button>
        </div>
      </div>
    </div>
    <div class="screen-label">SCR-SHE-08 · SHE Verification Screen</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon" style="background:#00838F">SHE</div>
        <span class="app-name">IOI SHE ICAR · Verification</span>
        <div class="user-chip"><div class="avatar" style="background:#004D40">VR</div> SHE Verificator</div>
      </div>
      <div style="background:linear-gradient(135deg,#004D40,#00838F);padding:12px 16px;color:#fff;display:flex;gap:16px;align-items:flex-start">
        <div>
          <div style="font-family:monospace;font-size:16px;font-weight:800;color:#80CBC4">2026-06-0012</div>
          <div style="font-size:10px;color:#80CBC4;margin-top:2px">Evidence submitted 20 Jun 2026 · Awaiting SHE verification</div>
          <div style="margin-top:6px;display:flex;gap:6px">
            <span class="badge" style="background:rgba(255,255,255,.15);color:#E0F2F1">Safety</span>
            <span class="badge badge-amber">⚠ Awaiting verification</span>
          </div>
        </div>
        <div style="margin-left:auto;text-align:right">
          <div style="font-size:10px;color:#80CBC4">Recipient</div>
          <div style="font-size:12px;color:#fff;font-weight:600">Maintenance Dept</div>
          <div style="font-size:10px;color:#80CBC4;margin-top:4px">Reply No.</div>
          <div style="font-size:12px;color:#fff;font-weight:600">1st cycle</div>
        </div>
      </div>
      <div class="form-wrap" style="max-height:240px">
        <div style="padding:10px 16px;background:#E0F7FA;border-bottom:1px solid #B2EBF2;font-size:11px;color:#006064">
          📎 Evidence submitted: corrective_action_evidence.pdf · before_after_photos.zip
        </div>
        <div class="form-section">
          <div class="form-section-hdr" style="background:#004D40"><span>Verification Decision</span><span class="badge-sm">SHE Verificator Only</span></div>
          <div class="form-fields">
            <div class="field-group">
              <div class="field-label">Implementation Status <span class="req">*</span></div>
              <div class="field-input select">Completed  ▾</div>
            </div>
            <div class="field-group">
              <div class="field-label">Verification Notes</div>
              <div class="field-input multiline">All 3 corrective actions confirmed implemented. PPE compliance re-checked on 20 Jun. SHE toolbox conducted with 12 operators.</div>
            </div>
          </div>
        </div>
        <div class="action-bar">
          <div class="status-pill" style="background:#E0F2F1;color:#00838F;border-color:#80CBC4">STATUS: Evidence Submitted</div>
          <div class="spacer"></div>
          <button class="btn btn-danger">Withdraw ICAR</button>
          <button class="btn" style="background:#00838F;color:#fff">✓ Mark Implemented →</button>
        </div>
      </div>
    </div>
  </div>
  <!-- ── Right col: Recipient Reply + Workflow tracker ── -->
  <div class="screen-col">
    <div class="screen-label">SCR-SHE-04 · Recipient Reply — Root Cause & Corrective Actions</div>
    <div class="app-shell">
      <div class="app-bar">
        <div class="app-icon" style="background:#00838F">SHE</div>
        <span class="app-name">IOI SHE ICAR · Reply to Corrective Action Request</span>
        <div class="user-chip"><div class="avatar" style="background:#37474F">MT</div> Maintenance · Penang</div>
      </div>
      <!-- ICAR mini header -->
      <div class="icar-header">
        <div class="icar-no-block">
          <div class="icar-no">2026-06-0012</div>
          <div class="icar-meta">Issued 21 Jun 2026 · Respond by 05 Jul 2026</div>
          <div class="icar-badges">
            <span class="badge badge-amber">Reply due in 14 days</span>
            <span class="badge" style="background:rgba(255,255,255,.12);color:#E0F2F1">1st Reply</span>
          </div>
        </div>
        <div class="icar-info">
          <div class="icar-field">Finding</div>
          <div class="icar-val">PPE non-compliance at Tank Farm Area B — no safety glasses/gloves</div>
          <div class="icar-field" style="margin-top:6px">Category</div>
          <div class="icar-val">Safety</div>
        </div>
      </div>
      <!-- Workflow stepper -->
      <div class="stepper">
        <div class="step">
          <div class="step-dot done">✓</div>
          <span class="step-label done">SHE Request</span>
        </div>
        <div class="step-arrow done-line"></div>
        <div class="step">
          <div class="step-dot active">2</div>
          <span class="step-label active">Recipient Reply</span>
        </div>
        <div class="step-arrow"></div>
        <div class="step">
          <div class="step-dot pending">3</div>
          <span class="step-label">HOD Review</span>
        </div>
        <div class="step-arrow"></div>
        <div class="step">
          <div class="step-dot pending">4</div>
          <span class="step-label">SHE Comment</span>
        </div>
        <div class="step-arrow"></div>
        <div class="step">
          <div class="step-dot pending">5</div>
          <span class="step-label">Evidence</span>
        </div>
        <div class="step-arrow"></div>
        <div class="step">
          <div class="step-dot pending">6</div>
          <span class="step-label">Verification</span>
        </div>
      </div>
      <div class="form-wrap" style="max-height:490px">
        <div class="form-section">
          <div class="form-section-hdr" style="background:#004D40"><span>01 · HOD Assignment</span></div>
          <div class="form-fields">
            <div class="field-row">
              <div class="field-group">
                <div class="field-label">Division/Dept Head <span class="req">*</span></div>
                <div class="field-input filled">Ahmad Kamal bin Razak (HOD Maintenance)</div>
              </div>
            </div>
            <div class="field-group">
              <div class="field-label">Non-Conformance Description <span class="req">*</span></div>
              <div class="field-input multiline">Lack of PPE enforcement during overtime shift. Standard operating procedure SOPOP-012 not followed by shift supervisor…</div>
            </div>
          </div>
        </div>
        <div class="form-section">
          <div class="form-section-hdr" style="background:#004D40"><span>02 · Root Cause Analysis</span></div>
          <div class="form-fields">
            <div class="field-group">
              <div class="field-label">RCA Method Used <span class="req">*</span> (select all applicable)</div>
              <div class="radio-row">
                <div class="radio-opt"><div class="radio-dot"></div> Brainstorming</div>
                <div class="radio-opt selected"><div class="radio-dot on"></div> 5 Ms</div>
                <div class="radio-opt selected"><div class="radio-dot on"></div> 5 Whys</div>
                <div class="radio-opt"><div class="radio-dot"></div> Others</div>
              </div>
            </div>
            <div class="field-group">
              <div class="field-label">Cause of Non-Conformance <span class="req">*</span></div>
              <div class="field-input multiline focused">Root cause: Lack of supervision during OT shift. Shift supervisor did not conduct pre-shift safety briefing. PPE station was also found understocked…</div>
            </div>
          </div>
        </div>
        <div class="form-section">
          <div class="form-section-hdr" style="background:#004D40">
            <span>03 · Corrections (Immediate Actions)</span>
            <span class="badge-sm">Up to 8 rows</span>
          </div>
          <div style="overflow-x:auto;padding:10px 14px 0">
            <table class="repeat-table" style="min-width:500px">
              <thead>
                <tr>
                  <th style="width:40%">Correction Action</th>
                  <th style="width:25%">PIC / Responsible</th>
                  <th style="width:20%">Target Date</th>
                  <th style="width:15%">Evidence</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><input class="mini-input" value="Restock PPE station — full inventory by 22 Jun"></td>
                  <td><input class="mini-input" value="Hamid (Store Keeper)"></td>
                  <td><input class="mini-input" value="22 Jun 2026"></td>
                  <td><input class="mini-input" placeholder="📎 attach"></td>
                </tr>
                <tr>
                  <td><input class="mini-input" value="Issue written warning to shift supervisor"></td>
                  <td><input class="mini-input" value="Ahmad Kamal (HOD)"></td>
                  <td><input class="mini-input" value="24 Jun 2026"></td>
                  <td><input class="mini-input" placeholder="📎 attach"></td>
                </tr>
                <tr>
                  <td><input class="mini-input" placeholder="+ Add correction…"></td>
                  <td><input class="mini-input" placeholder="PIC name"></td>
                  <td><input class="mini-input" placeholder="DD MMM YYYY"></td>
                  <td><input class="mini-input" placeholder="📎 attach"></td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="add-row">＋ Add row</div>
        </div>
        <div class="form-section">
          <div class="form-section-hdr" style="background:#004D40">
            <span>04 · Corrective Actions (Long-term)</span>
            <span class="badge-sm">Up to 6 rows</span>
          </div>
          <div style="overflow-x:auto;padding:10px 14px 0">
            <table class="repeat-table" style="min-width:500px">
              <thead>
                <tr>
                  <th style="width:40%">Corrective Action</th>
                  <th style="width:25%">PIC / Responsible</th>
                  <th style="width:20%">Target Date</th>
                  <th style="width:15%">Evidence</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><input class="mini-input" value="Revise SOPOP-012 — add mandatory pre-shift SHE check"></td>
                  <td><input class="mini-input" value="Rosli (SHE Mgr)"></td>
                  <td><input class="mini-input" value="30 Jun 2026"></td>
                  <td><input class="mini-input" placeholder="📎 attach"></td>
                </tr>
                <tr>
                  <td><input class="mini-input" placeholder="+ Add corrective action…"></td>
                  <td><input class="mini-input" placeholder="PIC name"></td>
                  <td><input class="mini-input" placeholder="DD MMM YYYY"></td>
                  <td><input class="mini-input" placeholder="📎 attach"></td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="add-row">＋ Add row</div>
        </div>
        <div class="action-bar">
          <div class="status-pill" style="background:#E0F2F1;color:#00838F;border-color:#80CBC4">ICAR: 2026-06-0012 · Reply Cycle 1</div>
          <div class="spacer"></div>
          <button class="btn btn-secondary">Save Draft</button>
          <button class="btn" style="background:#00838F;color:#fff">Send Reply → HOD Review</button>
        </div>
      </div>
    </div>
  </div>
</div>
<!-- ─── Legend ──────────────────────────── -->
<div class="legend">
  <span style="font-weight:700;color:var(--navy)">Legend:</span>
  <div class="legend-item"><div class="legend-dot" style="background:var(--green)"></div> Completed/Accepted state</div>
  <div class="legend-item"><div class="legend-dot" style="background:var(--sky)"></div> Active/In-progress state</div>
  <div class="legend-item"><div class="legend-dot" style="background:var(--amber)"></div> Pending action</div>
  <div class="legend-item"><div class="legend-dot" style="background:var(--red)"></div> Denied/Rejected</div>
  <div class="legend-item"><div class="legend-dot" style="background:var(--border)"></div> Upcoming/Not started</div>
  <div class="legend-item" style="margin-left:auto"><span class="conditional-tag">PENANG</span> Conditional fields (site/type aware)</div>
  <div style="color:var(--sub)">IOI M365 Migration · Power Apps Canvas App Mockup · v1.0 · Jun 2026</div>
</div>
</body>
</html>