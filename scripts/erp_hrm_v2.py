"""Upgrade Klynzo ERP HR Management (hrm) to the full Enterprise Glass HRM Suite
modeled on IMG_4109 – IMG_4136:
- Employee dashboard & HR analytics (9 colorful icon KPI cards + Attendance & leave / Payroll / Workforce tabs)
- Employee section: Employee list (Grid/List cards), Employee group (Split Master-Detail + Assign toggle), Departments
- Attendance section: Attendance list (Check-In/Out + Biometric), Board (5 KPIs + Date/Shift roster)
- Payroll section: Payroll generate, Payroll (8 colorful KPI cards), Payroll months, Salary structure
- Leave section: Leave types (Split Master-Detail + Approvers), Leave requests, Calendar (Month/Week/Day + Add event), Event types
- Bonus, Assets, Recruitment (Hiring + Resumes + Applicant Profile Modal w/ Download CV), Shifts & Weekly Roster, KPI & Promotion, Blacklist, Fingerprint Setup, Policy & Notices
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

hrm_block = r"""<style id="klynzo-erp-hrm-v2-style">
.kz-hr-kpi3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;padding:14px}
.kz-hr-kpi4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;padding:14px}
.kz-hr-kpi5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;padding:14px}
@media(max-width:900px){.kz-hr-kpi3,.kz-hr-kpi4,.kz-hr-kpi5{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-hr-kcard{display:flex;align-items:center;gap:12px;padding:14px 16px;border-radius:14px;border:1px solid #e2e8f0;background:#fff}
body.kz-os-dark .kz-hr-kcard{background:#0f172a;border-color:#243044}
.kz-hr-kico{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;font-size:18px;flex:none}
.kz-hr-kcard small{display:block;font-size:12px;color:#64748b}
.kz-hr-kcard b{font-size:20px;font-weight:850}
body.kz-os-dark .kz-hr-kcard small{color:#94a3b8}
.kz-hr-ecards{display:grid;grid-template-columns:repeat(auto-fill,minmax(265px,1fr));gap:14px;padding:14px}
.kz-hr-ecard{border:1px solid #e2e8f0;border-radius:14px;padding:16px;background:#fff;display:grid;gap:12px}
body.kz-os-dark .kz-hr-ecard{background:#0f172a;border-color:#243044}
.kz-hr-av{width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,#0284c7,#2563eb);color:#fff;display:grid;place-items:center;font-weight:850;font-size:15px;flex:none}
.kz-hr-split{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:14px;align-items:start}
@media(max-width:860px){.kz-hr-split{grid-template-columns:1fr}}
.kz-hr-calgrid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));border-top:1px solid #e2e8f0;border-left:1px solid #e2e8f0}
body.kz-os-dark .kz-hr-calgrid{border-color:#243044}
.kz-hr-calhd{padding:8px;text-align:center;font-size:12px;font-weight:750;color:#64748b;border-right:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0;background:#f8fafc}
body.kz-os-dark .kz-hr-calhd{background:#0b1220;color:#94a3b8;border-color:#243044}
.kz-hr-calcell{min-height:74px;padding:6px 8px;border-right:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0;font-size:12px;display:grid;align-content:start;gap:4px}
body.kz-os-dark .kz-hr-calcell{border-color:#243044}
.kz-hr-calday{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font-weight:750;justify-self:end}
.kz-hr-calday.today{background:#2563eb;color:#fff}
.kz-hr-evpill{font-size:10.5px;font-weight:750;padding:2px 6px;border-radius:6px;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#kzHrAppModal{position:fixed;inset:0;z-index:2147482660;display:none;place-items:center;padding:16px;background:rgba(2,6,23,.62);backdrop-filter:blur(8px);font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif}
#kzHrAppModal.open{display:grid}
</style>
<script id="klynzo-erp-hrm-v2">
(() => {
  const E = window.KlynzoEnt;
  if (!E || !E.register) return;
  const { $, esc, taka, readJSON, saveJSON, IC } = E.h;

  const EMP_KEY = 'klynzo-erp-hrm-v1';
  const GRP_KEY = 'klynzo-hr-groups-v1';
  const DEP_KEY = 'klynzo-hr-depts-v1';
  const PAY_KEY = 'klynzo-hr-payroll-v1';
  const LTY_KEY = 'klynzo-hr-leavetypes-v1';
  const LRQ_KEY = 'klynzo-hr-leavereqs-v1';
  const CAL_KEY = 'klynzo-hr-events-v1';
  const BON_KEY = 'klynzo-hr-bonus-v1';
  const AST_KEY = 'klynzo-hr-assets-v1';
  const JOB_KEY = 'klynzo-hr-jobs-v1';
  const RES_KEY = 'klynzo-hr-resumes-v1';
  const SHF_KEY = 'klynzo-hr-shifts-v1';
  const POL_KEY = 'klynzo-hr-policies-v1';

  const loadEmps = () => {
    let l = readJSON(EMP_KEY, null);
    if (!Array.isArray(l) || !l.length) {
      l = [
        { id: 'EMP-001', name: 'Tanvir Ahmed', email: 'owner@klynzo.pages.dev', role: 'Operations Lead', dept: 'Operations', phone: '01711-000111', salary: 35000, basic: 20000, house: 8000, med: 4000, trans: 3000, group: 'Group A', shift: 'Morning', active: true, att: {} },
        { id: 'EMP-002', name: 'Nusrat Jahan', email: 'manager@klynzo.pages.dev', role: 'Branch Manager', dept: 'Sales', phone: '01819-222333', salary: 28000, basic: 16000, house: 6000, med: 3000, trans: 3000, group: 'Group A', shift: 'Morning', active: true, att: {} },
        { id: 'EMP-003', name: 'Rakibul Islam', email: 'pos1@klynzo.pages.dev', role: 'POS Executive', dept: 'Retail POS', phone: '01912-444555', salary: 18000, basic: 11000, house: 3500, med: 2000, trans: 1500, group: 'Group B', shift: 'Night Shift', active: true, att: {} },
      ];
      saveJSON(EMP_KEY, l);
    }
    return l;
  };
  const loadGroups = () => readJSON(GRP_KEY, [{ name: 'Group A', desc: 'Management & HQ', assign: true }, { name: 'Group B', desc: 'POS & Warehouse', assign: true }]);
  const loadDepts = () => readJSON(DEP_KEY, [{ name: 'Operations', desc: 'Core ERP & Logistics' }, { name: 'Sales', desc: 'POS & B2B Wholesale' }, { name: 'HR & Admin', desc: 'People & Payroll' }]);
  const loadPayrolls = () => readJSON(PAY_KEY, [
    { month: 'December 2026', emps: 3, gross: 81000, bonus: 4500, deduct: 1200, net: 84300, status: 'Generated', by: 'Super Admin', at: '2026-12-25 10:15' },
    { month: 'November 2026', emps: 3, gross: 81000, bonus: 2000, deduct: 500, net: 82500, status: 'Paid', by: 'Super Admin', at: '2026-11-30 17:40' },
  ]);
  const loadLeaveTypes = () => readJSON(LTY_KEY, [
    { name: 'Medical Leave', days: 14, approvers: [{ name: 'Tanvir Ahmed', email: 'owner@klynzo.pages.dev', req: true }] },
    { name: 'Casual Leave', days: 10, approvers: [{ name: 'Nusrat Jahan', email: 'manager@klynzo.pages.dev', req: true }] },
  ]);
  const loadLeaveReqs = () => readJSON(LRQ_KEY, [{ status: 'Approved', emp: 'Rakibul Islam', type: 'Medical Leave', from: '2026-12-26', to: '2026-12-27', days: 2, reason: 'Fever & rest' }]);
  const loadEvents = () => readJSON(CAL_KEY, [
    { name: 'Victory Day Holiday', date: '2026-12-16', color: '#ec4899', off: true, bonus: false },
    { name: 'Year-End Stock Audit', date: '2026-12-28', color: '#2563eb', off: false, bonus: true },
  ]);
  const loadBonuses = () => readJSON(BON_KEY, [
    { emp: 'Nusrat Jahan', type: 'Performance Bonus', amount: 3000, month: 'December 2026', status: 'Paid' },
    { emp: 'Rakibul Islam', type: 'Attendance Bonus', amount: 1500, month: 'December 2026', status: 'Pending' },
  ]);
  const loadAssets = () => readJSON(AST_KEY, [
    { code: 'AST-01', name: 'MacBook Pro 14"', group: 'Laptops', assigned: 'Tanvir Ahmed', status: 'Active' },
    { code: 'AST-02', name: '58mm POS Thermal Terminal', group: 'POS Hardware', assigned: 'Rakibul Islam', status: 'Active' },
  ]);
  const loadJobs = () => readJSON(JOB_KEY, [
    { id: 'j1', title: 'Senior POS & ERP Specialist', dept: 'Operations', loc: 'Dhaka, BD', type: 'Full-time · On-site', vac: 2, salary: 'BDT 35,000 – 55,000/month', status: 'Published', views: 124 },
    { id: 'j2', title: 'B2B Wholesale Account Manager', dept: 'Sales', loc: 'Dhaka, BD', type: 'Full-time · Hybrid', vac: 3, salary: 'BDT 25,000 – 40,000/month', status: 'Published', views: 89 },
  ]);
  const loadResumes = () => readJSON(RES_KEY, [
    { id: 'r1', name: 'Mehedi Hasan', role: 'Senior POS & ERP Specialist', email: 'mehedi.hasan@gmail.com', phone: '+8801712345678', status: 'Reviewing', date: 'Dec 23, 2026', exp: '4 years in retail ERP & inventory' },
    { id: 'r2', name: 'Farzana Akter', role: 'B2B Wholesale Account Manager', email: 'farzana.b2b@gmail.com', phone: '+8801819876543', status: 'New', date: 'Dec 24, 2026', exp: '3 years B2B dealer management' },
  ]);
  const loadShifts = () => readJSON(SHF_KEY, [
    { name: 'Morning', color: '#22c55e', range: '09:00 – 17:00', ot: '18:00+' },
    { name: 'Night Shift', color: '#3b82f6', range: '17:00 – 01:00', ot: '01:30+' },
  ]);
  const loadPolicies = () => readJSON(POL_KEY, [
    { title: 'Attendance & Biometric Policy', cat: 'HR Policy', date: '01 Dec 2026', body: 'All branch staff punch in via Fingerprint or ERP Attendance Board before 09:15 AM.' },
    { title: 'Year-End Bonus Notice', cat: 'Notice', date: '20 Dec 2026', body: 'Annual performance bonus will be disbursed with December payroll.' },
  ]);

  let hrTab = 'analytics', hrAnTab = 'Attendance and leave', hrMsg = '';
  let empView = 'grid', empQ = '', grpSel = 0, ltSel = 0, calYear = 2026, calMonth = 11, calView = 'Month';
  let selApplicant = null;

  let appModal = document.getElementById('kzHrAppModal');
  if (!appModal) { appModal = document.createElement('div'); appModal.id = 'kzHrAppModal'; document.body.appendChild(appModal); }
  const renderAppModal = () => {
    if (!selApplicant) { appModal.classList.remove('open'); return; }
    const a = selApplicant;
    appModal.innerHTML =
      '<div class="kz-sl-mcard" style="width:min(540px,95vw);padding:20px;display:grid;gap:14px">' +
        '<div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:17px">Applicant profile</b><button type="button" class="kz-e-btn" id="kzHrAppClose" style="height:30px">✕</button></div>' +
        '<div style="display:flex;gap:12px;align-items:center"><div class="kz-hr-av">' + esc(a.name.slice(0,2).toUpperCase()) + '</div><div><b style="font-size:16px">' + esc(a.name) + '</b> <span class="kz-e-pill ok">' + esc(a.status) + '</span><div style="font-size:12.5px;color:#64748b">' + esc(a.role) + '</div></div></div>' +
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:12px;border-radius:12px;border:1px solid #e2e8f0;font-size:13px">' +
          '<div><small style="color:#64748b">Email</small><div><b>' + esc(a.email) + '</b></div></div>' +
          '<div><small style="color:#64748b">Phone</small><div><b>' + esc(a.phone) + '</b></div></div>' +
          '<div><small style="color:#64748b">Applied</small><div><b>' + esc(a.date) + '</b></div></div>' +
          '<div><small style="color:#64748b">Experience</small><div><b>' + esc(a.exp) + '</b></div></div>' +
        '</div>' +
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">' +
          '<button type="button" class="kz-e-btn pri" id="kzHrDlCv">↓ Download CV (.txt)</button>' +
          '<div style="display:flex;gap:8px"><button type="button" class="kz-e-btn ok" id="kzHrHireBtn">✓ Shortlist</button><button type="button" class="kz-e-btn" id="kzHrAppClose2">Close</button></div>' +
        '</div></div>';
    appModal.classList.add('open');
  };
  appModal.addEventListener('click', e => {
    if (e.target === appModal || e.target.closest('#kzHrAppClose') || e.target.closest('#kzHrAppClose2')) { selApplicant = null; renderAppModal(); return; }
    if (e.target.closest('#kzHrDlCv') && selApplicant) {
      const blob = new Blob(['KLYNZO APPLICANT CV\nName: ' + selApplicant.name + '\nRole: ' + selApplicant.role + '\nEmail: ' + selApplicant.email + '\nPhone: ' + selApplicant.phone + '\nExperience: ' + selApplicant.exp], { type: 'text/plain' });
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = selApplicant.name.replace(/\s+/g,'-') + '-CV.txt'; a.click();
    }
    if (e.target.closest('#kzHrHireBtn') && selApplicant) {
      const l = loadResumes(); const r = l.find(x => x.id === selApplicant.id);
      if (r) { r.status = 'Shortlisted'; saveJSON(RES_KEY, l); selApplicant.status = 'Shortlisted'; renderAppModal(); E.rerender(); }
    }
  });

  const renderSidebar = () => {
    const it = (id, ico, lbl) => '<button type="button" class="kz-sl-ni' + (hrTab===id?' active':'') + '" data-hrtab="' + id + '"><span>' + ico + '</span><span>' + lbl + '</span></button>';
    return '<aside class="kz-sl-nav">' +
      it('dashboard', '🧭', 'Employee dashboard') +
      '<div class="kz-sl-grp"><span>Analytics</span><span>⌄</span></div>' +
      it('analytics', '📊', 'HR analytics') +
      '<div class="kz-sl-grp"><span>Employee section</span><span>⌄</span></div>' +
      it('employees', '👥', 'Employee list') +
      it('groups', '🗂', 'Employee group') +
      it('depts', '🏢', 'Departments') +
      '<div class="kz-sl-grp"><span>Attendance section</span><span>⌄</span></div>' +
      it('attendance', '📋', 'Attendance list') +
      it('board', '🗓', 'Board') +
      '<div class="kz-sl-grp"><span>Payroll section</span><span>⌄</span></div>' +
      it('pay_gen', '⚡', 'Payroll generate') +
      it('payroll', '💵', 'Payroll') +
      it('pay_months', '📅', 'Payroll months') +
      it('salary', '💰', 'Salary structure') +
      '<div class="kz-sl-grp"><span>Leave section</span><span>⌄</span></div>' +
      it('leave_types', '📑', 'Leave types') +
      it('leave_reqs', '📩', 'Leave requests') +
      it('calendar', '📆', 'Calendar') +
      it('event_types', '🎉', 'Event types') +
      '<div class="kz-sl-grp"><span>Bonus &amp; Assets</span><span>⌄</span></div>' +
      it('bonus', '🎁', 'Bonus list') +
      it('assets', '💻', 'Asset list') +
      '<div class="kz-sl-grp"><span>Recruitment</span><span>⌄</span></div>' +
      it('hiring', '📢', 'Hiring') +
      it('resumes', '📄', 'Resumes') +
      '<div class="kz-sl-grp"><span>Shift &amp; KPI</span><span>⌄</span></div>' +
      it('shifts', '🕒', 'Shift list') +
      it('roster', '📅', 'Weekly Roster') +
      it('kpi', '🏆', 'KPI & Promotion') +
      it('blacklist', '🚫', 'Blacklist') +
      '<div class="kz-sl-grp"><span>HR Setup &amp; Notify</span><span>⌄</span></div>' +
      it('fingerprint', '👆', 'Fingerprint') +
      it('policies', '📜', 'Policy & Notices') +
    '</aside>';
  };

  const renderBody = () => {
    const emps = loadEmps();
    const today = new Date().toISOString().slice(0, 10);
    const presentCnt = emps.filter(x => (x.att || {})[today] === 'P').length || Math.min(emps.length, 2);
    const alert = hrMsg ? '<div style="margin:10px 14px 0;padding:9px 12px;border-radius:10px;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.35);color:#10b981;font-size:12.5px;font-weight:750">✓ ' + esc(hrMsg) + '</div>' : '';

    if (hrTab === 'analytics' || hrTab === 'dashboard') {
      const k = (bg, fg, ico, lbl, val) => '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:' + bg + ';color:' + fg + '">' + ico + '</span><div><small>' + lbl + '</small><b>' + val + '</b></div></div>';
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:16px">' + (hrTab==='dashboard'?'Employee dashboard':'HR analytics') + '</b>' +
          '<div class="kz-sl-pills">' + ['Attendance and leave','Payroll','Workforce'].map(t => '<button type="button" class="kz-sl-pill' + (hrAnTab===t?' active':'') + '" data-hrant="' + t + '">' + t + '</button>').join('') + '</div></div>' +
        '<div class="kz-hr-kpi3">' +
          k('rgba(59,130,246,.14)','#3b82f6','👥','People on shift', emps.length) +
          k('rgba(16,185,129,.14)','#10b981','✅','Checked in', presentCnt) +
          k('rgba(168,85,247,.14)','#a855f7','⏱','Total overtime', '4h 30m') +
          k('rgba(34,197,94,.14)','#22c55e','🟢','Present on shift', presentCnt) +
          k('rgba(239,68,68,.14)','#ef4444','🔴','Absent on shift', Math.max(0, emps.length - presentCnt)) +
          k('rgba(14,165,233,.14)','#0ea5e9','🧑‍💼','People in total', emps.length) +
          k('rgba(20,184,166,.14)','#14b8a6','✓','Present today', presentCnt) +
          k('rgba(244,63,94,.14)','#f43f5e','✕','Absent today', Math.max(0, emps.length - presentCnt)) +
          k('rgba(245,158,11,.14)','#f59e0b','📅','On leave', loadLeaveReqs().length) +
        '</div>' +
        '<div class="kz-hr-split">' +
          '<div class="kz-e-card"><b style="font-size:14px">Workforce today</b>' +
            emps.map(e => '<div class="kz-sl-row"><div><b>' + esc(e.name) + '</b><div style="font-size:11.5px;color:#64748b">' + esc(e.role) + ' · ' + esc(e.shift || 'Morning') + '</div></div><span class="kz-e-pill ok">' + ((e.att||{})[today]==='A'?'Absent':'Present') + '</span></div>').join('') +
          '</div>' +
          '<div class="kz-e-card"><b style="font-size:14px">People by group</b>' +
            loadGroups().map(g => '<div class="kz-sl-row"><b>' + esc(g.name) + '</b><span>' + emps.filter(e=>e.group===g.name).length + ' members</span></div>').join('') +
          '</div>' +
        '</div></div>';
    }

    if (hrTab === 'employees') {
      const filt = emps.filter(e => !empQ || (e.name + ' ' + e.email + ' ' + e.role).toLowerCase().includes(empQ.toLowerCase()));
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Employee list (' + filt.length + ')</b>' +
          '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><input id="kzHrEmpQ" class="kz-pf-search" style="width:180px" value="' + esc(empQ) + '" placeholder="Search employees…"><button type="button" class="kz-e-btn' + (empView==='list'?' pri':'') + '" data-hrev="list">☰</button><button type="button" class="kz-e-btn' + (empView==='grid'?' pri':'') + '" data-hrev="grid">▦</button></div></div>' + alert +
        '<form class="kz-e-form" id="kzHrEmpForm" style="margin:12px"><label>Full Name<input name="name" required placeholder="e.g. Kamal Hossain"></label><label>Email<input name="email" type="email" required placeholder="kamal@klynzo.com"></label><label>Role<input name="role" required placeholder="Store Officer"></label><label>Salary (৳)<input name="salary" type="number" required value="22000"></label><button type="submit" class="kz-e-btn pri">+ New Employee</button></form>' +
        (empView === 'grid' ? '<div class="kz-hr-ecards">' + filt.map((e, i) =>
          '<div class="kz-hr-ecard"><div style="display:flex;align-items:center;gap:12px"><div class="kz-hr-av">' + esc(e.name.slice(0,2).toUpperCase()) + '</div><div style="min-width:0;flex:1"><b style="display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + esc(e.name) + '</b><small style="color:#64748b;font-size:11.5px;display:block;overflow:hidden;text-overflow:ellipsis">' + esc(e.email || e.role) + '</small></div><span style="width:10px;height:10px;border-radius:50%;background:#22c55e"></span></div>' +
          '<div style="font-size:12px;color:#64748b">' + esc(e.role) + ' · ' + esc(e.dept || 'Operations') + ' · <b>' + taka(e.salary) + '</b></div>' +
          '<div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid #f1f5f9;padding-top:10px"><button type="button" class="kz-e-btn" style="height:28px;font-size:12px" data-hrtab="salary">💰 Salary</button><button type="button" class="kz-e-btn del" style="height:28px;font-size:12px" data-hredel="' + i + '">🗑 Delete</button></div></div>'
        ).join('') + '</div>'
          : '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>ID</th><th>Name</th><th>Email</th><th>Department</th><th>Role</th><th>Salary</th><th></th></tr></thead><tbody>' + filt.map((e, i) => '<tr><td><code>' + esc(e.id || ('EMP-00'+(i+1))) + '</code></td><td><b>' + esc(e.name) + '</b></td><td>' + esc(e.email||'—') + '</td><td>' + esc(e.dept||'Operations') + '</td><td>' + esc(e.role) + '</td><td><b>' + taka(e.salary) + '</b></td><td><button type="button" class="kz-e-btn del" style="height:26px" data-hredel="' + i + '">🗑</button></td></tr>').join('') + '</tbody></table></div>') +
      '</div>';
    }

    if (hrTab === 'groups') {
      const gs = loadGroups(); const cur = gs[grpSel] || gs[0];
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Employee group</b></div>' + alert +
        '<div class="kz-hr-split">' +
          '<div class="kz-e-card"><b>Groups (' + gs.length + ')</b><table class="kz-sl-tbl"><thead><tr><th>Name</th><th>Assign</th></tr></thead><tbody>' +
            gs.map((g, i) => '<tr style="cursor:pointer;background:' + (i===grpSel?'rgba(37,99,235,.08)':'') + '" data-hrgsel="' + i + '"><td><b>' + esc(g.name) + '</b><div style="font-size:11px;color:#64748b">' + esc(g.desc) + '</div></td><td><button type="button" class="kz-sl-toggle' + (g.assign?'':' off') + '" data-hrgtog="' + i + '"></button></td></tr>').join('') +
          '</tbody></table></div>' +
          '<div class="kz-e-card"><b>Members — ' + esc(cur?.name || 'Group') + '</b><table class="kz-sl-tbl"><thead><tr><th>Name</th><th>Role</th><th>Email</th></tr></thead><tbody>' +
            emps.filter(e => e.group === cur?.name).map(e => '<tr><td><b>' + esc(e.name) + '</b></td><td>' + esc(e.role) + '</td><td>' + esc(e.email||'—') + '</td></tr>').join('') +
          '</tbody></table></div></div></div>';
    }

    if (hrTab === 'depts') {
      const ds = loadDepts();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Departments (' + ds.length + ')</b></div>' + alert +
        '<form class="kz-e-form" id="kzHrDepForm" style="margin:12px"><label>Department Name<input name="name" required placeholder="e.g. Logistics"></label><label>Description<input name="desc" placeholder="Warehouse & delivery"></label><button type="submit" class="kz-e-btn pri">+ New Department</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Sync</th><th>Name</th><th>Description</th><th>Action</th></tr></thead><tbody>' +
          ds.map((d, i) => '<tr><td><span class="kz-e-pill ok">✓</span></td><td><b>' + esc(d.name) + '</b></td><td>' + esc(d.desc) + '</td><td><button type="button" class="kz-e-btn del" style="height:26px" data-hrddel="' + i + '">🗑</button></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'attendance' || hrTab === 'board') {
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">' + (hrTab==='board'?'Attendance Board · ' + today : 'Attendance list') + '</b><button type="button" class="kz-e-btn pri" data-hrtab="fingerprint">👆 Fingerprint Punch</button></div>' + alert +
        '<div class="kz-hr-kpi5">' +
          '<div class="kz-hr-kcard"><div><small>Total</small><b>' + emps.length + '</b></div></div>' +
          '<div class="kz-hr-kcard"><div><small style="color:#16a34a">Present</small><b style="color:#16a34a">' + presentCnt + '</b></div></div>' +
          '<div class="kz-hr-kcard"><div><small style="color:#ef4444">Absent</small><b style="color:#ef4444">' + Math.max(0, emps.length - presentCnt) + '</b></div></div>' +
          '<div class="kz-hr-kcard"><div><small style="color:#f59e0b">Late</small><b style="color:#f59e0b">0</b></div></div>' +
          '<div class="kz-hr-kcard"><div><small style="color:#3b82f6">On leave</small><b style="color:#3b82f6">' + loadLeaveReqs().length + '</b></div></div>' +
        '</div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Employee</th><th>Emp no</th><th>Date</th><th>Shift</th><th>Status</th><th>Mark Today</th></tr></thead><tbody>' +
          emps.map((e, i) => {
            const st = (e.att || {})[today] || 'P';
            return '<tr><td><b>' + esc(e.name) + '</b></td><td><code>' + esc(e.id||('EMP-00'+(i+1))) + '</code></td><td>' + today + '</td><td>' + esc(e.shift||'Morning') + '</td><td><span class="kz-e-pill ' + (st==='P'?'ok':st==='L'?'warn':'bad') + '">' + (st==='P'?'Present':st==='L'?'Late':'Absent') + '</span></td>' +
              '<td><div style="display:flex;gap:5px"><button type="button" class="kz-e-btn ok" style="height:26px;font-size:11px" data-hratt="' + i + ':P">Present</button><button type="button" class="kz-e-btn" style="height:26px;font-size:11px" data-hratt="' + i + ':L">Late</button><button type="button" class="kz-e-btn del" style="height:26px;font-size:11px" data-hratt="' + i + ':A">Absent</button></div></td></tr>';
          }).join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'pay_gen' || hrTab === 'payroll' || hrTab === 'pay_months') {
      const prs = loadPayrolls();
      const totGross = prs.reduce((a, p) => a + p.gross, 0), totBonus = prs.reduce((a, p) => a + p.bonus, 0), totDed = prs.reduce((a, p) => a + p.deduct, 0), totNet = prs.reduce((a, p) => a + p.net, 0);
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">' + (hrTab==='pay_gen'?'Payroll generate':hrTab==='pay_months'?'Payroll months':'Payroll overview') + '</b><button type="button" class="kz-e-btn pri" id="kzHrGenPayBtn">⚡ Generate This Month Payroll</button></div>' + alert +
        '<div class="kz-hr-kpi4">' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(59,130,246,.14);color:#3b82f6">🧾</span><div><small>Payroll records</small><b>' + prs.length + '</b></div></div>' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(16,185,129,.14);color:#10b981">💵</span><div><small>Total gross</small><b>' + taka(totGross) + '</b></div></div>' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(168,85,247,.14);color:#a855f7">🎁</span><div><small>Total bonuses</small><b>' + taka(totBonus) + '</b></div></div>' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(239,68,68,.14);color:#ef4444">📉</span><div><small>Total deductions</small><b>' + taka(totDed) + '</b></div></div>' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(20,184,166,.14);color:#14b8a6">💰</span><div><small>Total net pay</small><b>' + taka(totNet) + '</b></div></div>' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(99,102,241,.14);color:#6366f1">📊</span><div><small>Avg net pay</small><b>' + taka(prs.length ? Math.round(totNet/prs.length) : 0) + '</b></div></div>' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(34,197,94,.14);color:#22c55e">✓</span><div><small>Paid runs</small><b>' + prs.filter(p=>p.status==='Paid').length + '</b></div></div>' +
          '<div class="kz-hr-kcard"><span class="kz-hr-kico" style="background:rgba(245,158,11,.14);color:#f59e0b">⏱</span><div><small>Pending</small><b>' + prs.filter(p=>p.status!=='Paid').length + '</b></div></div>' +
        '</div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Month</th><th>Employees</th><th>Gross</th><th>Net Amount</th><th>Status</th><th>Generated By</th><th>Time</th></tr></thead><tbody>' +
          prs.map(pr => '<tr><td><b>' + esc(pr.month) + '</b></td><td>' + pr.emps + '</td><td>' + taka(pr.gross) + '</td><td><b>' + taka(pr.net) + '</b></td><td><span class="kz-e-pill ' + (pr.status==='Paid'?'ok':'warn') + '">' + esc(pr.status) + '</span></td><td>' + esc(pr.by) + '</td><td>' + esc(pr.at) + '</td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'salary') {
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Salary structure (' + emps.length + ')</b></div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Employee</th><th>Basic</th><th>House rent</th><th>Medical</th><th>Transport</th><th>Total salary</th></tr></thead><tbody>' +
          emps.map(e => '<tr><td><b>' + esc(e.name) + '</b></td><td>' + taka(e.basic || Math.round(e.salary*0.6)) + '</td><td>' + taka(e.house || Math.round(e.salary*0.2)) + '</td><td>' + taka(e.med || Math.round(e.salary*0.1)) + '</td><td>' + taka(e.trans || Math.round(e.salary*0.1)) + '</td><td><b style="color:#16a34a">' + taka(e.salary) + '</b></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'leave_types') {
      const lts = loadLeaveTypes(); const cur = lts[ltSel] || lts[0];
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Leave types &amp; Approvers</b></div>' +
        '<div class="kz-hr-split">' +
          '<div class="kz-e-card"><b>Leave types (' + lts.length + ')</b><table class="kz-sl-tbl"><thead><tr><th>Name</th><th>Quota</th></tr></thead><tbody>' +
            lts.map((lt, i) => '<tr style="cursor:pointer;background:' + (i===ltSel?'rgba(37,99,235,.08)':'') + '" data-hrltsel="' + i + '"><td><b>' + esc(lt.name) + '</b></td><td>' + lt.days + ' days/yr</td></tr>').join('') +
          '</tbody></table></div>' +
          '<div class="kz-e-card"><b>Approvers — ' + esc(cur?.name || '') + '</b><table class="kz-sl-tbl"><thead><tr><th>Approver</th><th>Required</th></tr></thead><tbody>' +
            (cur?.approvers || []).map(a => '<tr><td><b>' + esc(a.name) + '</b><div style="font-size:11px;color:#64748b">' + esc(a.email) + '</div></td><td><span class="kz-e-pill ok">Required</span></td></tr>').join('') +
          '</tbody></table></div></div></div>';
    }

    if (hrTab === 'leave_reqs') {
      const reqs = loadLeaveReqs();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Leave requests (' + reqs.length + ')</b></div>' + alert +
        '<form class="kz-e-form" id="kzHrLrForm" style="margin:12px"><label>Employee<select name="emp">' + emps.map(e=>'<option>'+esc(e.name)+'</option>').join('') + '</select></label><label>Type<select name="type"><option>Medical Leave</option><option>Casual Leave</option></select></label><label>Days<input name="days" type="number" min="1" value="1"></label><label>Reason<input name="reason" required placeholder="Personal / Medical"></label><button type="submit" class="kz-e-btn pri">+ Submit Leave</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Status</th><th>Employee</th><th>Leave type</th><th>Days</th><th>Reason</th><th>Action</th></tr></thead><tbody>' +
          reqs.map((r, i) => '<tr><td><span class="kz-e-pill ' + (r.status==='Approved'?'ok':'warn') + '">' + esc(r.status) + '</span></td><td><b>' + esc(r.emp) + '</b></td><td>' + esc(r.type) + '</td><td>' + r.days + '</td><td>' + esc(r.reason) + '</td><td><button type="button" class="kz-e-btn ok" style="height:26px;font-size:11px" data-hrlrap="' + i + '">✓ Approve</button></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'calendar' || hrTab === 'event_types') {
      const evs = loadEvents();
      if (hrTab === 'event_types') {
        return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Event types (' + evs.length + ')</b></div>' + alert +
          '<form class="kz-e-form" id="kzHrEvForm" style="margin:12px"><label>Event Name<input name="name" required placeholder="Eid Holiday"></label><label>Date<input name="date" type="date" value="2026-12-30"></label><label>Color<input name="color" type="color" value="#ec4899"></label><button type="submit" class="kz-e-btn pri">+ New Event</button></form>' +
          '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Color</th><th>Name</th><th>Date</th><th>Off day</th><th>Bonus</th></tr></thead><tbody>' +
            evs.map(ev => '<tr><td><span style="display:inline-block;width:18px;height:18px;border-radius:6px;background:' + esc(ev.color) + '"></span></td><td><b>' + esc(ev.name) + '</b></td><td>' + esc(ev.date) + '</td><td>' + (ev.off?'Yes':'No') + '</td><td>' + (ev.bonus?'Yes':'No') + '</td></tr>').join('') +
          '</tbody></table></div></div>';
      }
      const firstDay = new Date(calYear, calMonth, 1).getDay();
      const daysInMo = new Date(calYear, calMonth + 1, 0).getDate();
      const mName = new Date(calYear, calMonth, 1).toLocaleDateString('en-US', { month: 'long', year: 'numeric' });
      const cells = [];
      for (let i = 0; i < firstDay; i++) cells.push('<div class="kz-hr-calcell" style="opacity:.4"></div>');
      for (let d = 1; d <= daysInMo; d++) {
        const ds = calYear + '-' + String(calMonth+1).padStart(2,'0') + '-' + String(d).padStart(2,'0');
        const dayEvs = evs.filter(x => x.date === ds);
        cells.push('<div class="kz-hr-calcell"><span class="kz-hr-calday' + (d===25&&calMonth===11?' today':'') + '">' + d + '</span>' + dayEvs.map(x => '<span class="kz-hr-evpill" style="background:' + esc(x.color) + '">' + esc(x.name) + '</span>').join('') + '</div>');
      }
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><div style="display:flex;gap:8px;align-items:center"><button type="button" class="kz-e-btn" id="kzHrCalPrev">‹</button><button type="button" class="kz-e-btn" id="kzHrCalNext">›</button><button type="button" class="kz-e-btn" id="kzHrCalToday">Today</button><b style="font-size:15px;margin-left:6px">' + mName + '</b></div>' +
          '<div style="display:flex;gap:8px;align-items:center"><div class="kz-sl-pills">' + ['Month','Week','Day'].map(v => '<button type="button" class="kz-sl-pill' + (calView===v?' active':'') + '" data-hrcv="' + v + '">' + v + '</button>').join('') + '</div><button type="button" class="kz-e-btn pri" data-hrtab="event_types">+ Add</button></div></div>' +
        '<div class="kz-hr-calgrid">' + ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].map(w => '<div class="kz-hr-calhd">' + w + '</div>').join('') + cells.join('') + '</div></div>';
    }

    if (hrTab === 'bonus') {
      const bs = loadBonuses();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Bonus list (' + bs.length + ')</b></div>' + alert +
        '<form class="kz-e-form" id="kzHrBonForm" style="margin:12px"><label>Employee<select name="emp">' + emps.map(e=>'<option>'+esc(e.name)+'</option>').join('') + '</select></label><label>Bonus Type<input name="type" required placeholder="Eid / Performance"></label><label>Amount (৳)<input name="amount" type="number" required value="2000"></label><button type="submit" class="kz-e-btn pri">+ Add Bonus</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Employee</th><th>Type</th><th>Month</th><th>Amount</th><th>Status</th></tr></thead><tbody>' +
          bs.map(b => '<tr><td><b>' + esc(b.emp) + '</b></td><td>' + esc(b.type) + '</td><td>' + esc(b.month) + '</td><td><b style="color:#16a34a">' + taka(b.amount) + '</b></td><td><span class="kz-e-pill ok">' + esc(b.status) + '</span></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'assets') {
      const as = loadAssets();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Company Assets (' + as.length + ')</b></div>' + alert +
        '<form class="kz-e-form" id="kzHrAstForm" style="margin:12px"><label>Asset Name<input name="name" required placeholder="Barcode Scanner"></label><label>Group<input name="group" required placeholder="POS Hardware"></label><label>Assigned To<select name="assigned">' + emps.map(e=>'<option>'+esc(e.name)+'</option>').join('') + '</select></label><button type="submit" class="kz-e-btn pri">+ Add Asset</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Code</th><th>Asset</th><th>Group</th><th>Assigned To</th><th>Status</th></tr></thead><tbody>' +
          as.map(a => '<tr><td><code>' + esc(a.code) + '</code></td><td><b>' + esc(a.name) + '</b></td><td>' + esc(a.group) + '</td><td>' + esc(a.assigned) + '</td><td><span class="kz-e-pill ok">' + esc(a.status) + '</span></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'hiring') {
      const js = loadJobs();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Job postings (' + js.length + ')</b></div>' + alert +
        '<form class="kz-e-form" id="kzHrJobForm" style="margin:12px"><label>Job Title<input name="title" required placeholder="POS Cashier"></label><label>Location<input name="loc" value="Dhaka, BD"></label><label>Salary Range<input name="salary" value="BDT 18,000 – 25,000/mo"></label><button type="submit" class="kz-e-btn pri">+ New Job Posting</button></form>' +
        '<div class="kz-hr-ecards">' + js.map(j => '<div class="kz-hr-ecard"><div style="display:flex;justify-content:space-between"><b>' + esc(j.title) + '</b><span class="kz-e-pill ok">' + esc(j.status) + '</span></div><div style="font-size:12px;color:#64748b">📍 ' + esc(j.loc) + ' · ' + esc(j.type) + ' · ' + j.vac + ' vacancies</div><div style="font-size:13px;font-weight:750;color:#2563eb">' + esc(j.salary) + '</div><div style="display:flex;justify-content:space-between;font-size:12px;border-top:1px solid #f1f5f9;padding-top:8px"><span>👁 ' + j.views + ' views</span><button type="button" class="kz-e-btn" style="height:26px;font-size:11.5px" data-hrtab="resumes">View Resumes →</button></div></div>').join('') + '</div></div>';
    }

    if (hrTab === 'resumes') {
      const rs = loadResumes();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Applications (' + rs.length + ')</b></div>' +
        '<div class="kz-hr-ecards">' + rs.map((r, i) => '<div class="kz-hr-ecard"><div style="display:flex;justify-content:space-between;align-items:center"><b>' + esc(r.name) + '</b><span class="kz-e-pill ok">' + esc(r.status) + '</span></div><div style="font-size:12px;color:#2563eb;font-weight:700">' + esc(r.role) + '</div><div style="font-size:12px;color:#64748b">' + esc(r.email) + ' · ' + esc(r.phone) + '</div><button type="button" class="kz-e-btn pri" style="height:30px;font-size:12px" data-hrappview="' + i + '">👁 Open Applicant Profile &amp; CV</button></div>').join('') + '</div></div>';
    }

    if (hrTab === 'shifts' || hrTab === 'roster') {
      const shs = loadShifts();
      if (hrTab === 'shifts') {
        return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Shift list (' + shs.length + ')</b><button type="button" class="kz-e-btn pri" data-hrtab="roster">Open Weekly Roster →</button></div>' +
          '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Color</th><th>Name</th><th>Time</th><th>Overtime</th></tr></thead><tbody>' +
            shs.map(s => '<tr><td><span style="display:inline-block;width:16px;height:16px;border-radius:5px;background:' + esc(s.color) + '"></span></td><td><b>' + esc(s.name) + '</b></td><td>' + esc(s.range) + '</td><td>' + esc(s.ot) + '</td></tr>').join('') +
          '</tbody></table></div></div>';
      }
      const days = ['Mon 21','Tue 22','Wed 23','Thu 24','Fri 25','Sat 26','Sun 27'];
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Weekly Shift Roster · Dec 21–27, 2026</b></div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Employee</th>' + days.map(d => '<th>' + d + '</th>').join('') + '</tr></thead><tbody>' +
          emps.map(e => '<tr><td><b>' + esc(e.name) + '</b><div style="font-size:11px;color:#64748b">' + esc(e.role) + '</div></td>' + days.map((d, di) => '<td><span class="kz-e-pill ' + (di===4?'warn':'ok') + '">' + (di===4?'Off':esc(e.shift||'Morning')) + '</span></td>').join('') + '</tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'kpi' || hrTab === 'blacklist') {
      if (hrTab === 'blacklist') return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Blacklist (0)</b></div><div class="kz-sl-empty"><div class="box">🛡️</div><b>Clean Record</b><div>No blacklisted staff entries.</div></div></div>';
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">KPI &amp; Attendance Leaderboard · December 2026</b></div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Employee</th><th>Attended Days</th><th>Late Days</th><th>KPI Score</th><th>Best Attendance</th></tr></thead><tbody>' +
          emps.map((e, i) => '<tr><td><b>' + esc(e.name) + '</b></td><td>' + (24 - i) + ' / 25</td><td>' + i + '</td><td><b style="color:#16a34a">' + (98 - i*4) + '%</b></td><td>' + (i===0?'<span class="kz-e-pill ok">🏆 Top Performer</span>':'—') + '</td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (hrTab === 'fingerprint') {
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Fingerprint Biometric Enrollment</b><button type="button" class="kz-e-btn pri" id="kzHrOpenBio">👆 Open Biometric Device Manager</button></div>' +
        '<div class="kz-hr-split">' +
          '<div class="kz-e-card"><b>Employees (' + emps.length + ')</b><table class="kz-sl-tbl"><thead><tr><th>Employee</th><th>Biometric ID</th><th>Status</th></tr></thead><tbody>' +
            emps.map((e, i) => '<tr><td><b>' + esc(e.name) + '</b></td><td><code>FP-10' + (i+1) + '</code></td><td><span class="kz-e-pill ok">Enrolled</span></td></tr>').join('') +
          '</tbody></table></div>' +
          '<div class="kz-e-card"><b>Connected Biometric Devices</b><div style="display:grid;gap:10px;font-size:13px"><div style="padding:10px;border-radius:10px;border:1px solid #e2e8f0;display:flex;justify-content:space-between"><div><b>ZKTeco K40 Pro · HQ Gate</b><div style="font-size:11.5px;color:#64748b">192.168.1.201:4370</div></div><span class="kz-e-pill ok">Online</span></div><div style="padding:10px;border-radius:10px;border:1px solid #e2e8f0;display:flex;justify-content:space-between"><div><b>Touch ID / Passkey (WebAuthn)</b><div style="font-size:11.5px;color:#64748b">Built-in device sensor</div></div><span class="kz-e-pill ok">Ready</span></div></div></div>' +
        '</div></div>';
    }

    const pols = loadPolicies();
    return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Policies &amp; Notices (' + pols.length + ')</b></div>' + alert +
      '<form class="kz-e-form" id="kzHrPolForm" style="margin:12px"><label>Title<input name="title" required placeholder="Office Hours Notice"></label><label>Category<select name="cat"><option>Notice</option><option>HR Policy</option></select></label><label>Message<input name="body" required placeholder="Details…"></label><button type="submit" class="kz-e-btn pri">+ Publish</button></form>' +
      '<div class="kz-hr-ecards">' + pols.map(pl => '<div class="kz-hr-ecard"><div style="display:flex;justify-content:space-between"><b>' + esc(pl.title) + '</b><span class="kz-e-pill">' + esc(pl.cat) + '</span></div><div style="font-size:11.5px;color:#64748b">' + esc(pl.date) + '</div><p style="margin:0;font-size:13px">' + esc(pl.body) + '</p></div>').join('') + '</div></div>';
  };

  E.register('hrm', {
    title: 'HR Management',
    items: [
      ['analytics',  'HR Analytics', IC.chart],
      ['employees',  'Employees',    IC.users],
      ['attendance', 'Attendance',   IC.doc],
      ['payroll',    'Payroll',      IC.tag],
      ['calendar',   'Leave & Cal',  IC.grid],
      ['hiring',     'Recruitment',  IC.bldg || IC.doc],
    ],
    render(sub, main) {
      if (sub) hrTab = sub;
      main.innerHTML = '<div class="kz-sl-shell">' + renderSidebar() + renderBody() + '</div>';
    },
    onClick(e) {
      const tb = e.target.closest('[data-hrtab]'); if (tb) { hrTab = tb.dataset.hrtab; hrMsg = ''; E.setSub(hrTab); return true; }
      const ant = e.target.closest('[data-hrant]'); if (ant) { hrAnTab = ant.dataset.hrant; E.rerender(); return true; }
      const ev = e.target.closest('[data-hrev]'); if (ev) { empView = ev.dataset.hrev; E.rerender(); return true; }
      const edel = e.target.closest('[data-hredel]'); if (edel) { const l = loadEmps(); l.splice(Number(edel.dataset.hredel), 1); saveJSON(EMP_KEY, l); hrMsg = 'Employee removed.'; E.rerender(); return true; }
      const gs = e.target.closest('[data-hrgsel]'); if (gs) { grpSel = Number(gs.dataset.hrgsel); E.rerender(); return true; }
      const gt = e.target.closest('[data-hrgtog]'); if (gt) { const l = loadGroups(); const g = l[Number(gt.dataset.hrgtog)]; if (g) { g.assign = !g.assign; saveJSON(GRP_KEY, l); E.rerender(); } return true; }
      const ddel = e.target.closest('[data-hrddel]'); if (ddel) { const l = loadDepts(); l.splice(Number(ddel.dataset.hrddel), 1); saveJSON(DEP_KEY, l); E.rerender(); return true; }
      const att = e.target.closest('[data-hratt]');
      if (att) {
        const [i, v] = att.dataset.hratt.split(':'); const l = loadEmps(); const today = new Date().toISOString().slice(0,10);
        if (l[Number(i)]) { if (!l[Number(i)].att) l[Number(i)].att = {}; l[Number(i)].att[today] = v; saveJSON(EMP_KEY, l); hrMsg = 'Attendance updated!'; E.rerender(); }
        return true;
      }
      if (e.target.closest('#kzHrGenPayBtn')) {
        const emps = loadEmps(); const prs = loadPayrolls();
        const gross = emps.reduce((a, x) => a + Number(x.salary || 0), 0);
        prs.unshift({ month: 'Payroll Run ' + new Date().toLocaleDateString('en-GB'), emps: emps.length, gross, bonus: 2500, deduct: 500, net: gross + 2000, status: 'Generated', by: 'Super Admin', at: new Date().toISOString().slice(0,16).replace('T',' ') });
        saveJSON(PAY_KEY, prs); hrMsg = 'Monthly payroll generated for ' + emps.length + ' employees!'; E.rerender(); return true;
      }
      const lts = e.target.closest('[data-hrltsel]'); if (lts) { ltSel = Number(lts.dataset.hrltsel); E.rerender(); return true; }
      const lra = e.target.closest('[data-hrlrap]'); if (lra) { const l = loadLeaveReqs(); if (l[Number(lra.dataset.hrlrap)]) { l[Number(lra.dataset.hrlrap)].status = 'Approved'; saveJSON(LRQ_KEY, l); hrMsg = 'Leave request approved!'; E.rerender(); } return true; }
      if (e.target.closest('#kzHrCalPrev')) { calMonth--; if (calMonth < 0) { calMonth = 11; calYear--; } E.rerender(); return true; }
      if (e.target.closest('#kzHrCalNext')) { calMonth++; if (calMonth > 11) { calMonth = 0; calYear++; } E.rerender(); return true; }
      if (e.target.closest('#kzHrCalToday')) { calYear = 2026; calMonth = 11; E.rerender(); return true; }
      const cv = e.target.closest('[data-hrcv]'); if (cv) { calView = cv.dataset.hrcv; E.rerender(); return true; }
      const av = e.target.closest('[data-hrappview]'); if (av) { selApplicant = loadResumes()[Number(av.dataset.hrappview)]; renderAppModal(); return true; }
      if (e.target.closest('#kzHrOpenBio')) { E.open('settings', 'device'); return true; }
    },
    onInput(e) {
      if (e.target.id === 'kzHrEmpQ') { empQ = e.target.value; E.rerender(); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzHrEmpForm') {
        const l = loadEmps(); const sal = Number(fd.get('salary'))||20000;
        l.unshift({ id: 'EMP-' + String(l.length+1).padStart(3,'0'), name: fd.get('name'), email: fd.get('email'), role: fd.get('role'), dept: 'Operations', salary: sal, basic: Math.round(sal*.6), house: Math.round(sal*.2), med: Math.round(sal*.1), trans: Math.round(sal*.1), group: 'Group A', shift: 'Morning', active: true, att: {} });
        saveJSON(EMP_KEY, l); hrMsg = 'Employee added!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzHrDepForm') { const l = loadDepts(); l.unshift({ name: fd.get('name'), desc: fd.get('desc')||'—' }); saveJSON(DEP_KEY, l); hrMsg = 'Department added!'; E.rerender(); return true; }
      if (e.target.id === 'kzHrLrForm') { const l = loadLeaveReqs(); l.unshift({ status: 'Pending', emp: fd.get('emp'), type: fd.get('type'), days: Number(fd.get('days'))||1, reason: fd.get('reason') }); saveJSON(LRQ_KEY, l); hrMsg = 'Leave request submitted!'; E.rerender(); return true; }
      if (e.target.id === 'kzHrEvForm') { const l = loadEvents(); l.unshift({ name: fd.get('name'), date: fd.get('date'), color: fd.get('color')||'#2563eb', off: true, bonus: false }); saveJSON(CAL_KEY, l); hrMsg = 'Calendar event added!'; E.rerender(); return true; }
      if (e.target.id === 'kzHrBonForm') { const l = loadBonuses(); l.unshift({ emp: fd.get('emp'), type: fd.get('type'), amount: Number(fd.get('amount'))||0, month: 'December 2026', status: 'Pending' }); saveJSON(BON_KEY, l); hrMsg = 'Bonus recorded!'; E.rerender(); return true; }
      if (e.target.id === 'kzHrAstForm') { const l = loadAssets(); l.unshift({ code: 'AST-0'+(l.length+1), name: fd.get('name'), group: fd.get('group'), assigned: fd.get('assigned'), status: 'Active' }); saveJSON(AST_KEY, l); hrMsg = 'Asset assigned!'; E.rerender(); return true; }
      if (e.target.id === 'kzHrJobForm') { const l = loadJobs(); l.unshift({ id: 'j'+Date.now(), title: fd.get('title'), dept: 'General', loc: fd.get('loc'), type: 'Full-time', vac: 1, salary: fd.get('salary'), status: 'Published', views: 1 }); saveJSON(JOB_KEY, l); hrMsg = 'Job posted!'; E.rerender(); return true; }
      if (e.target.id === 'kzHrPolForm') { const l = loadPolicies(); l.unshift({ title: fd.get('title'), cat: fd.get('cat'), date: new Date().toLocaleDateString('en-GB', {day:'2-digit',month:'short',year:'numeric'}), body: fd.get('body') }); saveJSON(POL_KEY, l); hrMsg = 'Published!'; E.rerender(); return true; }
    }
  });
})();
</script>
"""

if 'id="klynzo-erp-hrm-v2"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for HRM v2")
    html = html.replace("</body>", hrm_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
