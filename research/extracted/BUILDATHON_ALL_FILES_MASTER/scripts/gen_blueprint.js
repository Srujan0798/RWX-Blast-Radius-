// BLAST RADIUS — Master Blueprint & Sprint Roadmap (Builders Buildathon 2026, RWX track)
// Recipe: R1 cover, DM-1 Deep Cyan palette (tech/AI). English report, Profile A fonts.
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  ImageRun, PageBreak, Header, Footer, PageNumber, NumberFormat,
  AlignmentType, HeadingLevel, WidthType, BorderStyle, ShadingType,
  SectionType, TableLayoutType, LevelFormat, TableOfContents,
} = require("docx");
const fs = require("fs");

const OUT = "/home/z/my-project/download/blast-radius-blueprint/BLAST_RADIUS_Blueprint_and_Roadmap_v1.docx";
const ASSETS = "/home/z/my-project/scripts/assets";

// ---------- Palette: DM-1 Deep Cyan (tech) ----------
const P = {
  bg: "162235", accent: "37DCF2",
  cover: { titleColor: "FFFFFF", subtitleColor: "B0B8C0", metaColor: "90989F", footerColor: "687078" },
  tbl: { headerBg: "1B6B7A", headerText: "FFFFFF", accentLine: "1B6B7A", innerLine: "C8DDE2", surface: "EDF3F5" },
  heading: "155E70", secondary: "5B6B7D", body: "000000",
};
const EN = { ascii: "Times New Roman", eastAsia: "SimSun" };
const ENH = { ascii: "Times New Roman", eastAsia: "SimHei" };

const NONE = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const allNoBorders = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };
const noBorders = { top: NONE, bottom: NONE, left: NONE, right: NONE };

// ---------- Inline mini-markup: **bold** -> bold TextRun ----------
function parseRuns(text, base) {
  const runs = [];
  const parts = String(text).split(/\*\*/);
  for (let i = 0; i < parts.length; i++) {
    if (parts[i] === "") continue;
    runs.push(new TextRun(Object.assign({ text: parts[i], bold: i % 2 === 1 }, base)));
  }
  return runs.length ? runs : [new TextRun(Object.assign({ text: "" }, base))];
}

// ---------- Building blocks ----------
function h1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1, alignment: AlignmentType.CENTER, keepNext: true,
    spacing: { before: 360, after: 160, line: 312 },
    children: [new TextRun({ text, bold: true, size: 32, color: P.heading, font: ENH })],
  });
}
function h2(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_2, keepNext: true,
    spacing: { before: 240, after: 120, line: 312 },
    children: [new TextRun({ text, bold: true, size: 28, color: P.heading, font: ENH })],
  });
}
function para(text, opts) {
  const o = opts || {};
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    spacing: { line: 312, after: o.after !== undefined ? o.after : 120 },
    keepNext: !!o.keepNext,
    children: parseRuns(text, { size: 24, color: P.body, font: EN }),
  });
}
function bullet(text) {
  return new Paragraph({
    bullet: { level: 0 }, alignment: AlignmentType.JUSTIFIED,
    spacing: { line: 312, after: 80 },
    children: parseRuns(text, { size: 24, color: P.body, font: EN }),
  });
}
function numbered(ref, text) {
  return new Paragraph({
    numbering: { reference: ref, level: 0 }, alignment: AlignmentType.JUSTIFIED,
    spacing: { line: 312, after: 80 },
    children: parseRuns(text, { size: 24, color: P.body, font: EN }),
  });
}
let tableNo = 0, figNo = 0;
function tCaption(text) {
  tableNo += 1;
  return new Paragraph({
    keepNext: true, alignment: AlignmentType.CENTER,
    spacing: { before: 160, after: 80, line: 312 },
    children: [new TextRun({ text: "Table " + tableNo + ": " + text, bold: true, size: 21, color: P.heading, font: EN })],
  });
}
function fCaption(text) {
  figNo += 1;
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 80, after: 160, line: 312 },
    children: [new TextRun({ text: "Figure " + figNo + ": " + text, bold: true, size: 21, color: P.heading, font: EN })],
  });
}
function cellParas(text, opts) {
  const o = opts || {};
  const lines = String(text).split("\n");
  return lines.map((ln) => new Paragraph({
    alignment: o.center ? AlignmentType.CENTER : AlignmentType.LEFT,
    spacing: { line: 276 },
    children: parseRuns(ln, { size: 21, color: o.color || P.body, font: EN, bold: !!o.bold }),
  }));
}
function mkTable(widths, header, rows) {
  const headerRow = new TableRow({
    tableHeader: true, cantSplit: true,
    children: header.map((t, i) => new TableCell({
      shading: { type: ShadingType.CLEAR, fill: P.tbl.headerBg },
      margins: { top: 60, bottom: 60, left: 120, right: 120 },
      width: { size: widths[i], type: WidthType.PERCENTAGE },
      children: cellParas(t, { bold: true, color: P.tbl.headerText, center: true }),
    })),
  });
  const dataRows = rows.map((r, ri) => new TableRow({
    cantSplit: true,
    children: r.map((t, i) => new TableCell({
      shading: ri % 2 === 1 ? { type: ShadingType.CLEAR, fill: P.tbl.surface } : undefined,
      margins: { top: 60, bottom: 60, left: 120, right: 120 },
      width: { size: widths[i], type: WidthType.PERCENTAGE },
      children: cellParas(t),
    })),
  }));
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: {
      top: { style: BorderStyle.SINGLE, size: 4, color: P.tbl.accentLine },
      bottom: { style: BorderStyle.SINGLE, size: 4, color: P.tbl.accentLine },
      left: NONE, right: NONE,
      insideHorizontal: { style: BorderStyle.SINGLE, size: 2, color: P.tbl.innerLine },
      insideVertical: NONE,
    },
    rows: [headerRow].concat(dataRows),
  });
}
function fig(file, wPx, hPx, caption) {
  const buf = fs.readFileSync(ASSETS + "/" + file);
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 40 },
      children: [new ImageRun({ data: buf, transformation: { width: wPx, height: hPx }, type: "png" })],
    }),
    fCaption(caption),
  ];
}

// ---------- Cover recipe R1 (validated) with ASCII-aware title width ----------
function splitTitleLines(title, charsPerLine) {
  if (title.length <= charsPerLine) return [title];
  const breakAfter = new Set([...",.;:!?", ..."-_/", " ", "\t"]);
  const lines = []; let remaining = title;
  while (remaining.length > charsPerLine) {
    let breakAt = -1;
    for (let i = charsPerLine; i >= Math.floor(charsPerLine * 0.6); i--) {
      if (i < remaining.length && breakAfter.has(remaining[i - 1])) { breakAt = i; break; }
    }
    if (breakAt === -1) {
      const limit = Math.min(remaining.length, Math.ceil(charsPerLine * 1.3));
      for (let i = charsPerLine + 1; i < limit; i++) {
        if (breakAfter.has(remaining[i - 1])) { breakAt = i; break; }
      }
    }
    if (breakAt === -1) breakAt = charsPerLine;
    lines.push(remaining.slice(0, breakAt).trim());
    remaining = remaining.slice(breakAt).trim();
  }
  if (remaining) lines.push(remaining);
  if (lines.length > 1 && lines[lines.length - 1].length <= 2) {
    const last = lines.pop(); lines[lines.length - 1] += last;
  }
  return lines;
}
function calcTitleLayout(title, maxWidthTwips, preferredPt, minPt) {
  preferredPt = preferredPt || 40; minPt = minPt || 24;
  const isAscii = /^[\x00-\x7F]*$/.test(title);
  const charW = (pt) => pt * (isAscii ? 11 : 20);
  const cpl = (pt) => Math.floor(maxWidthTwips / charW(pt));
  let titlePt = preferredPt, lines;
  while (titlePt >= minPt) {
    const c = cpl(titlePt);
    if (c < 2) { titlePt -= 2; continue; }
    lines = splitTitleLines(title, c);
    if (lines.length <= 3) break;
    titlePt -= 2;
  }
  if (!lines || lines.length > 3) { lines = splitTitleLines(title, cpl(minPt)); titlePt = minPt; }
  return { titlePt, titleLines: lines };
}
function calcCoverSpacing(params) {
  const p = Object.assign({ titleLineCount: 1, titlePt: 36, hasSubtitle: false, hasEnglishLabel: false,
    metaLineCount: 0, fixedHeight: 800, pageHeight: 16838, marginTop: 0, marginBottom: 0 }, params);
  const SAFETY = 1200;
  const usable = p.pageHeight - p.marginTop - p.marginBottom - SAFETY;
  const titleH = p.titleLineCount * (p.titlePt * 23 + 200);
  const subH = p.hasSubtitle ? (12 * 23 + 600) : 0;
  const enH = p.hasEnglishLabel ? (9 * 23 + 600) : 0;
  const metaH = p.metaLineCount * (10 * 23 + 100);
  const implicit = 3 * 300;
  const content = titleH + subH + enH + metaH + p.fixedHeight + implicit;
  const remaining = Math.max(usable - content, 400);
  const FOOTER_MIN = 800;
  const rawTop = Math.floor(remaining * 0.45), rawBottom = Math.floor(remaining * 0.45);
  const bottomSpacing = Math.max(rawBottom, FOOTER_MIN);
  const topSpacing = Math.max(rawTop - Math.max(0, FOOTER_MIN - rawBottom), 400);
  const midSpacing = Math.max(remaining - topSpacing - bottomSpacing, 0);
  return { topSpacing, midSpacing, bottomSpacing };
}
function buildCoverR1(config) {
  const C = config.palette;
  const padL = 1200, padR = 800;
  const availableWidth = 11906 - padL - padR - 300;
  const layout = calcTitleLayout(config.title, availableWidth, 40, 24);
  const titlePt = layout.titlePt, titleLines = layout.titleLines;
  const titleSize = titlePt * 2;
  const spacing = calcCoverSpacing({
    titleLineCount: titleLines.length, titlePt,
    hasSubtitle: !!config.subtitle, hasEnglishLabel: !!config.englishLabel,
    metaLineCount: (config.metaLines || []).length, fixedHeight: 400,
  });
  const accentLeft = { style: BorderStyle.SINGLE, size: 8, color: C.accent, space: 12 };
  const children = [];
  children.push(new Paragraph({ spacing: { before: spacing.topSpacing } }));
  if (config.englishLabel) {
    children.push(new Paragraph({
      indent: { left: padL, right: padR }, spacing: { after: 500 },
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: C.accent, space: 8 } },
      children: [new TextRun({ text: config.englishLabel.split("").join("  "), size: 18, color: C.accent,
        font: { ascii: "Calibri", eastAsia: "SimHei" }, characterSpacing: 40 })],
    }));
  }
  for (let i = 0; i < titleLines.length; i++) {
    children.push(new Paragraph({
      indent: { left: padL },
      spacing: { after: i < titleLines.length - 1 ? 100 : 300, line: Math.ceil(titlePt * 23), lineRule: "atLeast" },
      children: [new TextRun({ text: titleLines[i], size: titleSize, bold: true,
        color: C.cover.titleColor, font: { eastAsia: "SimHei", ascii: "Arial" } })],
    }));
  }
  if (config.subtitle) {
    children.push(new Paragraph({
      indent: { left: padL }, spacing: { after: 800 },
      children: [new TextRun({ text: config.subtitle, size: 24, color: C.cover.subtitleColor,
        font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }));
  }
  for (const line of (config.metaLines || [])) {
    children.push(new Paragraph({
      indent: { left: padL + 200 }, spacing: { after: 80 },
      border: { left: accentLeft },
      children: [new TextRun({ text: line, size: 24, color: C.cover.metaColor,
        font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }));
  }
  children.push(new Paragraph({ spacing: { before: spacing.bottomSpacing } }));
  children.push(new Paragraph({
    indent: { left: padL, right: padR },
    border: { top: { style: BorderStyle.SINGLE, size: 2, color: C.accent, space: 8 } },
    spacing: { before: 200 },
    children: [
      new TextRun({ text: config.footerLeft || "", size: 16, color: C.cover.footerColor, font: { ascii: "Arial" } }),
      new TextRun({ text: "                                        " }),
      new TextRun({ text: config.footerRight || "", size: 16, color: C.cover.footerColor, font: { ascii: "Arial" } }),
    ],
  }));
  return [new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: allNoBorders,
    rows: [new TableRow({
      height: { value: 16838, rule: "exact" },
      children: [new TableCell({
        shading: { type: ShadingType.CLEAR, fill: C.bg }, borders: noBorders,
        children,
      })],
    })],
  })];
}

// ---------- Page furniture ----------
function pageHeader() {
  return new Header({ children: [new Paragraph({
    alignment: AlignmentType.CENTER, spacing: { after: 60 },
    children: [new TextRun({ text: "Blast Radius - Master Blueprint & Sprint Roadmap v1.0", size: 18, color: "808080", font: EN })],
  })] });
}
function pageFooter() {
  return new Footer({ children: [new Paragraph({
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "808080", font: EN })],
  })] });
}

// ---------- Body content ----------
const body = [];
// ===== 1. EXECUTIVE SUMMARY =====
body.push(h1("1. Executive Summary"));
body.push(para("This document locks our team onto the **RWX Blast Radius** track of the Builders Buildathon 2026 and converts the user's seven-mode multi-agent protocol into an executable sprint plan. It is issued as Decision D-0001 at 2026-11-21 12:40 IST. The competition is already live: it opened Saturday November 20 at 6:00 PM ET, and the final cutoff is **Sunday November 22, 11:00 AM ET (16:00 UTC, 21:30 IST)** - approximately **32 hours 50 minutes** from issuance. Every rule cited in this document was verified against the official track and buildathon pages at 2026-11-21 07:04 UTC; statements that remain unverified are quarantined in the Open Verification Register (Appendix A) and are never treated as fact."));
body.push(para("Three verified facts make this track highly winnable for an engineering-led team. First, the scoring formula pays for exactly what a disciplined pipeline can optimize: per commit, the busiest worker's test seconds plus 2 seconds per worker, plus our program's CPU seconds across the batch, plus a 300-second penalty for every commit where we leave out a test that fails. The official baseline (running every test on 3 workers) scores 1614.1 seconds; the current best non-baseline practice entry stands at 160.2 seconds, so roughly a **tenfold improvement is demonstrably achievable**. Second, the starter kit ships 30 sample commits **with the tests each one breaks** and a local scorer, which means we can iterate offline against a faithful oracle. Third, the 10-minute build phase explicitly permits running sqlglot's test suite to construct coverage, import and fixture maps that are then committed to the repository - the rules literally invite the precomputed-map architecture."));
body.push(para("The selected architecture is hypothesis H3, the **Tiered Budgeted Selector**: a coverage-delta core (changed lines intersected with committed per-test coverage maps), reinforced by a static import-closure tier and a safety-rule tier for the unseen change types the organizers warn about, ranked by relevance and capped by an explicit per-commit time budget, then balanced across the optimal number of workers. Section 5 justifies this choice against two technically distinct alternatives. The sprint runs in six phases with GO/NO-GO gates at hours 6, 22 and 28 (Section 8), submits at least once per hour to bank the earlier-submission tie-break, and locks the final submission at least two hours before cutoff. Five governance ledgers (Section 9) and ten proof-of-work experiments (Section 10) keep every claim measurable. Provision is made for the user's boss protocols and plans to be merged through defined slots B1-B3 (Section 12) without violating verified rules or correctness-first priorities."));

// ===== 2. VERIFIED COMPETITION BASELINE =====
body.push(h1("2. Verified Competition Baseline"));
body.push(para("All facts in this section were retrieved from the official pages (joinbuilders.org/buildathon and /buildathon/tracks/blast-radius) on **2026-11-21 at 07:04 UTC (12:34 IST)**. Where the exact wording of a rule matters to our design, the wording is quoted or tightly paraphrased. Anything not confirmable from the pages or the starter kit is listed as an open verification item, not asserted."));
body.push(tCaption("Verified rules baseline (official pages, retrieved 2026-11-21 07:04 UTC)"));
body.push(mkTable([26, 74],
  ["Item", "Verified detail"],
  [
    ["Task", "Given a code change (patch) to sqlglot (a Python SQL parser/translator), output the subset of tests to run so that no failing test is missed, at minimal cost. Output one JSON line per commit: {\"commit\": \"k7q2\", \"workers\": [[12, 845, 901], [3, 77]]}; each inner list is one worker's test numbers; at most 8 workers; no duplicate test within a commit; only test numbers from tests.json; empty array runs nothing."],
    ["Score formula", "For each commit: recorded test seconds of its busiest worker plus 2 seconds per worker (up to 8). Plus: our program's CPU seconds across the batch (running sqlglot tests while deciding is allowed and charged here). Plus: 300 seconds for each commit where we leave out any test that fails. Final score is the middle total of 3 runs, rounded to 0.1 s."],
    ["What counts as failing", "pytest reports a failure, error or timeout, or the test's file cannot be imported. Tests with subtests count as one test - one failing subtest fails the entire test. Organizers warn: even changes that only add comments are not guaranteed to be harmless."],
    ["Practice data", "Starter kit blast-radius-sample.tar.gz: a working selector, 30 sample commits with the tests each one breaks (ground truth), and the local scorer."],
    ["Final evaluation", "Unseen commits, including change types not in practice; about 1.5x as many commits as practice (approx. 45). At least the top 5 entries are scored 5 times each on the same unseen commits; middle total counts. Cutoff: Sunday 4:00 PM UTC."],
    ["Runtime environment", "No network; 2 cores; 4 GB memory; 3 minutes for the whole batch (4.5 minutes in final); runs as user nobody with HOME=/tmp; read-only disk; 64 MB /tmp; max 256 processes."],
    ["Build environment", "Network access allowed; 4 cores; 8 GB memory; 10 minutes. We may install sqlglot and run its tests during the build to make coverage or import maps. Every submission is built from nothing; a map made once and committed builds in seconds."],
    ["Submission", "Public GitHub repository with a Dockerfile at the top; repository size limit 20 MB; no Git submodules or LFS files. Submit once per hour initially. A broken rule, crash, timeout, memory overrun or failed build rejects the submission with a reason and never changes the best score. Tie-break: earlier submission ranks first."],
    ["Forbidden", "Pre-computed answers looked up by patch; sharing code between teams; downloads from addresses our team controls; repository must remain public until results are published."],
    ["Prize / field", "USD 5,000 to the track winner (second place gets nothing). 164 teams on the practice board. Practice board carries no prize; only final unseen-commit scores count."],
  ]));
body.push(para("Two structural readings follow directly from this table. First, the split between a networked 10-minute build phase and an offline 3-minute run phase is an explicit invitation to **precompute at build time and look up at run time**: build the coverage/import maps once, commit them into the repository, and make the runtime selector a fast, deterministic pure function of the diff and the maps. Second, the runtime side is full of hard ceilings that punish any waste: 3 minutes of wall time for the whole batch, read-only disk, 64 MB /tmp, 256 processes and a 20 MB repository cap that the maps themselves must fit inside. Both readings shape the architecture in Section 5.", { after: 120 }));
body.push(tCaption("Build phase versus runtime phase"));
body.push(mkTable([24, 38, 38],
  ["Dimension", "Build phase (Docker build)", "Runtime phase (scoring)"],
  [
    ["Network", "Allowed", "None"],
    ["Compute", "4 cores, 8 GB", "2 cores, 4 GB"],
    ["Time limit", "10 minutes", "3 minutes per batch (4.5 in final)"],
    ["Disk", "Usable (install, run tests)", "Read-only; 64 MB /tmp; HOME=/tmp"],
    ["Purpose", "Install deps; run sqlglot tests; build maps; commit maps", "Select tests per commit; harness runs selected tests on up to 8 workers"],
  ]));

// ===== 3. FIELD INTELLIGENCE =====
body.push(h1("3. Field Intelligence: Leaderboard and Opponents"));
body.push(para("The practice leaderboard at retrieval time showed 164 teams and a clear structural gap. The official RWX baseline - run every test across 3 workers - sits at 1614.1 seconds. Four public entries already beat it by roughly an order of magnitude, and one outlier entry reports 24.7 seconds, which implies near-perfect selection on the practice set: almost zero test seconds, low CPU, and no missed failing tests across all 30 practice commits. The snapshot is recorded below; the practice board itself carries no prize, so these numbers are intelligence about technique, not the target."));
body.push(tCaption("Practice leaderboard snapshot (retrieved 2026-11-21 07:04 UTC)"));
body.push(mkTable([40, 25, 35],
  ["Entry", "Score (s)", "Reading"],
  [
    ["RWX official baseline", "1614.1", "Run everything on 3 workers; the score to beat by design"],
    ["1273141592655", "24.7", "Outlier: near-zero test seconds and no misses on practice data"],
    ["041212", "160.2", "Best ordinary entry at retrieval: ~10x better than baseline"],
    ["32@GMUNVIS", "185.6", "Strong mid-band entry"],
    ["642696", "216.4", "Strong mid-band entry"],
  ]));
body.push(...fig("leaderboard.png", 520, 230, "Practice leaderboard snapshot versus official baseline (lower is better)."));
body.push(para("Three conclusions follow. First, the mid-band at 160-220 seconds shows that a serious coverage-based selector with worker balancing is already worth ~1400 seconds of savings; our Phase 2 target (local score at or below 250 seconds, zero misses) would put us in that band, and Phase 3-4 tuning aims through it. Second, the 24.7-second outlier proves the scoring floor on practice data is very low, but it is a **practice-board artifact**: the final board rescores on about 45 unseen commits including change types not present in practice, so a thin, practice-tuned selector is exactly the design that collapses at the final. We will treat the outlier as evidence of the ceiling, not as the target. Third, with 164 teams, a top-5 final rescore slot is realistically within reach if we hold a zero-miss discipline; tie-breaking favors earlier submissions, which is why Phase 0 submits immediately and every subsequent hour."));

// ===== 4. SCORING ECONOMICS =====
body.push(h1("4. Scoring Economics and the Cost Model"));
body.push(para("Write the verified score as a per-commit model. For commit c, with b(c) the busiest worker's recorded test seconds, k(c) the number of workers used (1..8), CPU the selector's CPU seconds across the batch, and M the number of commits where at least one failing test was left out:"));
body.push(para("**Total = SUM over commits of [ b(c) + 2*k(c) ] + CPU + 300*M**, with the final result taken as the middle of 3 runs.", { after: 120 }));
body.push(para("The official baseline divides into 1614.1 / 30 = **53.8 seconds per commit** of average cost. Every selective strategy is judged against that anchor. The 300-second miss penalty is the only explosive term, so the decisive question is: how expensive may a selection become before it is no longer worth the miss risk it carries? Break-even: a selection saves delta = 53.8 - (b + 2k) per commit against the baseline, and is worthwhile as long as the per-commit miss probability stays under delta / 300. The computed table below (arithmetic verified by script) shows how generous that margin is for disciplined selections."));
body.push(tCaption("Break-even analysis against the verified baseline (per-commit, illustrative configurations)"));
body.push(mkTable([28, 18, 18, 18, 18],
  ["Selection shape", "Cost (s)", "Savings (s)", "Break-even miss rate", "Verdict"],
  [
    ["b = 6 s, 1 worker", "8.0", "45.8", "15.3%", "Very safe"],
    ["b = 10 s, 2 workers", "14.0", "39.8", "13.3%", "Safe"],
    ["b = 20 s, 4 workers", "28.0", "25.8", "8.6%", "Acceptable with strong maps"],
    ["b = 40 s, 8 workers", "56.0", "-2.2", "Never worthwhile", "Reject - costlier than baseline"],
  ]));
body.push(para("Reading: a lean selection costing 8-14 seconds per commit tolerates a per-commit miss rate of 13-15 percent before it loses to the baseline - and published regression-test-selection techniques operate well below that on parser-style codebases with good maps. The corollary is equally important: **bloated selections are self-defeating**. A 40-second selection on 8 workers is already worse than running everything. This is why our architecture imposes a hard budget cap and prunes by ranked relevance rather than adding insurance without limit.", { after: 120 }));
body.push(para("**Wall-clock budget.** The whole batch must finish in 3 minutes (4.5 in the final). If commits are processed sequentially (open verification OV-1), the busiest-worker seconds summed over commits must fit under roughly 180 seconds minus selector overhead - about **6.0 seconds per commit** (the final's 270 s over ~45 commits gives the same 6.0 s/commit). The budget capper in Section 5 enforces this ceiling per commit; if parallel processing across commits is confirmed by the local scorer, the cap loosens and hyperparameters are retuned at Gate G2."));
body.push(para("**Worker-count optimization.** For a commit whose selected tests total T seconds of work, splitting across k workers with near-even loads gives cost T/k + 2k, minimized at k* = round(sqrt(T/2)), capped at 8 and floored at 1. Verified examples: T = 8 s gives k* = 2 (cost 8.0 s versus 10.0 s on one worker); T = 18 s gives k* = 3 (12.0 s versus 20.0 s); T = 32 s gives k* = 4 (16.0 s versus 34.0 s). Assignment inside the chosen k uses greedy longest-processing-time balancing, since only the busiest worker's seconds are billed."));
body.push(para("**CPU discipline.** The selector's own CPU seconds are billed 1:1. Decision-time test running is legal but almost never worth it: a minute of decision-time pytest is a minute of score. Design constraints: maps preloaded into memory once, O(1) set intersections per commit, no decision-time test execution except a whitelisted emergency path, target CPU at or below 15 seconds for a whole batch."));

// ===== 5. WINNING HYPOTHESES =====
body.push(h1("5. Winning Hypotheses and Selected Architecture"));
body.push(para("Per the user's protocol, at least two technically distinct winning hypotheses must be developed before any single architecture is locked. All three below are compatible with the verified rules; they differ in mechanism, cost profile and, above all, in failure behavior on unseen commits - the only evaluation that pays."));
body.push(h2("5.1 Hypothesis H1 - Static dependency closure"));
body.push(para("At build time, parse the pinned sqlglot source into an import/symbol graph and map every test to the modules and symbols it statically exercises (imports, references, fixture usage). At run time, extract the commit's changed files and symbols, take the transitive dependency closure, and select the tests attached to affected nodes. Strength: extremely fast at run time (graph lookups only), deterministic, tiny CPU, small map size. Weakness: static analysis underestimates dynamic behavior - parametrized tests, fixture-driven imports, monkey-patching and conftest coupling all produce misses; each miss costs 300 seconds, so pure-static precision must be inflated with conservative margins, which erodes the time savings that justify the approach."));
body.push(h2("5.2 Hypothesis H2 - Coverage-delta selection"));
body.push(para("At build time, run sqlglot's test suite once under a coverage tracer and commit a compact map of which source lines each test executes (the Ekstazi / STARTS family of regression test selection). At run time, parse the diff, collect changed lines, and select every test whose covered lines intersect the changed lines. Strength: execution-verified mapping is far more precise than static closure; run-time cost is a set intersection; the map is committed once and rebuilds are instant, exactly as the rules suggest. Weakness: a regression can manifest without line overlap (import-time side effects, global state, environment assumptions), and changes to test infrastructure (conftest, fixtures) shift what tests execute without touching sqlglot itself; both need supplementary rules."));
body.push(h2("5.3 Selected: Hypothesis H3 - Tiered Budgeted Selector"));
body.push(para("H3 composes the two mechanisms plus a safety tier, under an explicit per-commit budget cap and worker balancing. Selection proceeds tier by tier; the union is ranked by relevance; the budget capper trims from the bottom; the balancer splits across k* workers."));
body.push(tCaption("H3 tier architecture"));
body.push(mkTable([16, 30, 34, 20],
  ["Tier", "Trigger / mechanism", "Content", "Character"],
  [
    ["T1 Coverage-delta core", "Diff lines intersect committed per-test coverage map", "All tests whose executed lines touch changed lines; ranked by overlap density", "Precision backbone"],
    ["T2 Static closure", "Import/symbol graph built at build time", "Tests statically attached to affected modules and symbols not already in T1", "Recall reinforcement"],
    ["T3 Safety rules", "Structural diff signatures (verified organizer warning: comment-only changes are not guaranteed harmless)", "conftest.py changes pull every test in scope; fixture/schema changes pull fixture users; docstring/doctest-sensitive tests for touched docstrings; import-integrity checks for touched test files; packaging changes widen to module-level canaries", "Unseen-type insurance"],
    ["Budget capper + balancer", "Per-commit wall budget (default 6.0 s busiest worker) and k* = round(sqrt(T/2))", "Trims lowest-ranked tests to fit; LPT-splits across the optimal worker count; k floored at 1, capped at 8", "Cost governor"],
  ]));
body.push(para("**Why H3 wins on the official metric.** The score rewards exactly three things: fewest billed seconds, zero misses, low CPU. T1 buys the savings (Section 4 shows an 8-14 second selection retains a 13-15 percent miss tolerance); T2 and T3 spend a measured fraction of that savings buying the miss rate down, which is the rational trade because one miss costs 300 seconds while a handful of extra tests cost single-digit seconds. Every adjustable constant (overlap thresholds, budget cap, tier weights) is a **global hyperparameter tuned once on the 30 practice commits with their published ground truth** - legitimate learning, not the forbidden patch-keyed lookup, and validated for overfitting on synthetic unseen commits in Experiment E4. A learned/ML selector was explicitly rejected: 30 labeled commits is too little training signal, and its decision boundary sits uncomfortably close to the anti-memorization rule for a rule set we cannot appeal."));

// ===== 6. COMPLIANCE DESIGN =====
body.push(h1("6. Compliance Design: Winning Inside the Rules"));
body.push(para("The anti-memorization rule is the one constraint that can disqualify an otherwise excellent solution, so compliance is designed in rather than reviewed after. The verified prohibition targets pre-computed answers looked up by patch - a mapping from known patches to known failing-test sets. Our design never keys any decision on the patch identity: the selector is a pure function of the diff content and the committed maps, and every tunable constant is a global hyperparameter. The mapping below shows how each verified rule is honored by a specific design element."));
body.push(tCaption("Rule-to-design compliance mapping"));
body.push(mkTable([42, 58],
  ["Verified rule", "Design response"],
  [
    ["Maps from the pinned commit are explicitly allowed (coverage, imports, fixtures); running sqlglot tests during build is allowed", "Coverage map, import/symbol graph and fixture map are built once in the Docker build and committed to the repository; rebuilds are instant by official design"],
    ["Forbidden: pre-computed answers looked up by patch", "No per-commit or per-patch lookup structures exist anywhere; selection = f(diff content, maps, global hyperparameters); audited at Gate G3 by the adversarial reviewer"],
    ["Forbidden: downloads from addresses our team controls", "Runtime has zero network calls; all artifacts ship inside the repository image"],
    ["Repository: public GitHub, Dockerfile at top, 20 MB cap, no submodules/LFS", "Map compression budget (Experiment E2); repository hygiene checklist in Phase 5; README documents the design and its compliance argument"],
    ["Runtime ceilings: 2 cores, 4 GB, 3-minute batch, 64 MB /tmp, read-only disk, 256 processes, user nobody", "Container parity testing (linux/amd64, user nobody); no temp writes beyond a few KB; at most 8 worker-referenced test assignments; wall budget enforced per commit"],
    ["Only test numbers from tests.json; no duplicates; at most 8 workers; one JSON line per commit", "Output serializer validates every emitted line against tests.json; duplicate-free LPT assignment; golden-file tests in CI"],
  ]));
body.push(para("Hyperparameter policy, stated once and binding: every threshold (coverage overlap cutoff, safety-tier widening rules, budget cap, worker-count formula constants) is a **named global constant** in the source, tuned exclusively on the 30 practice commits with their published ground truth, and reported in the repository README with its tuned value. If the boss protocols later introduce additional tooling (Section 12), the same policy applies: any change that would require reasoning of the form 'commit X looks like practice commit Y' is rejected by default."));

// ===== 7. SEVEN-MODE PROTOCOL INSTANTIATION =====
body.push(h1("7. Seven-Mode Protocol Instantiation and Skill Activation"));
body.push(para("The user's protocol prescribes seven modes. They are not run simultaneously - the protocol's own guidance is to activate each where it pays, one by one. The table records when each mode fires during this sprint and what deliverable proves it ran."));
body.push(tCaption("Mode-to-sprint mapping"));
body.push(mkTable([22, 40, 14, 24],
  ["Mode", "Blast Radius instantiation", "Activation", "Deliverable"],
  [
    ["M1 Council of Kangs", "Independent model perspectives review the architecture at Gate G2 and the freeze candidate at Gate G3; synthesis by the Technical Decision Maker, no simple voting", "Hours 22, 28", "Council memos in RESEARCH_LEDGER"],
    ["M2 Hierarchical agents", "Four senior roles direct three expert pods (Section 9); every task has an owner and acceptance criteria in TASK_GRAPH", "Whole sprint", "TASK_GRAPH.md"],
    ["M3 Research integration", "Ekstazi / STARTS / test-prioritization literature surveyed with per-paper fields (problem, technique, benefit, compatibility, cost, validation, metric impact)", "Hours 2-14", "RESEARCH_LEDGER entries R-001.."],
    ["M4 Skill ecosystem", "Relevance screen over the 30-skill library; 7 activated, 23 parked with recorded reasons (below)", "Hour 1", "Skill activation table"],
    ["M5 Harness engineering", "PLAN - DELEGATE - EXECUTE - TEST - OBSERVE - REVIEW - IMPROVE loop; every experiment lands in BENCHMARK_LEDGER before any code merge", "Whole sprint", "BENCHMARK_LEDGER.md"],
    ["M6 Graph engineering", "Import/symbol graph, test-to-symbol map and diff-to-module mapping are the actual product (T2 tier), not decoration", "Hours 6-22", "Static map builder code"],
    ["M7 Two-layer integration", "All dev-time AI infrastructure stays out of the submission; the shipped artifact is Dockerfile + deterministic selector + committed maps only", "Hours 22-32", "Submission repository"],
  ]));
body.push(para("**Skill activation screen (Mode 4).** From the 30-skill library, seven are activated for this sprint and the remaining twenty-three are parked. Parking is a decision, not an omission: a deterministic, offline, scored engineering deliverable gains nothing from presentation, marketing, career or document-design skills during a 33-hour sprint, and activating them would violate the protocol's own anti-complexity principle."));
body.push(tCaption("Activated skills and their sprint role"));
body.push(mkTable([24, 40, 36],
  ["Skill", "Role in this sprint", "Concrete output"],
  [
    ["Superpowers", "Engineering discipline: test-first for the selector and its validator", "Selector test suite; golden-file output tests"],
    ["GSD", "Task execution and unblocking across the sprint phases", "TASK_GRAPH updates each session"],
    ["BMAD Method", "Multi-agent orchestration for the senior-role pods", "Delegation briefs with acceptance criteria"],
    ["Graphify", "Tooling for building and diffing the import/symbol graph", "Static map builder (T2)"],
    ["Understand Anything", "Fast comprehension of the pinned sqlglot codebase and its test layout", "Architecture note in RESEARCH_LEDGER"],
    ["gstack", "Git worktree and branch hygiene for the solo/duo team", "Branch-per-experiment flow"],
    ["Claude-Mem", "Cross-session state continuity for long unattended stretches", "Session handoff notes in PROJECT_STATE"],
  ]));

// ===== 8. SPRINT ROADMAP =====
body.push(h1("8. Sprint Roadmap: Six Phases, Hour by Hour"));
body.push(para("T0 = Saturday 2026-11-21, 12:40 IST (07:10 UTC). Final cutoff = Sunday 2026-11-22, 21:30 IST (16:00 UTC): 32 hours 50 minutes of runway. The plan spends the first 2 hours making the board (any valid submission banks the earlier-submission tie-break), the middle hours building and hardening the selector, and the last 5 hours frozen except for measured tuning. One rule is absolute throughout: **submit at least once every hour** the submission API allows - a rejected submission never changes the best score, so there is no downside risk."));
body.push(...fig("sprint_timeline.png", 520, 194, "Six-phase sprint timeline with gates G1/G2/G3 and the final cutoff."));
body.push(tCaption("Phase plan with absolute windows (IST) and exit gates"));
body.push(mkTable([15, 22, 43, 20],
  ["Phase", "Window (IST)", "Core objectives", "Exit gate"],
  [
    ["P0 Ignition", "Sat 12:40-14:40", "Unpack starter kit; run provided selector + local scorer end-to-end; first submission on the board; docker linux/amd64 parity container on M4 Pro; ledgers live", "G0: valid submission recorded; scorer reproduces baseline"],
    ["P1 Ground Truth", "Sat 14:40-18:40", "E1 baseline measurements; parse 30 commits + failing-test ground truth; classify change types; OV-1/OV-2 resolved from scorer behavior", "G1 GO/NO-GO: parity within 2%; go decision D-0002 confirmed"],
    ["P2 Core Engine", "Sat 18:40-Sun 02:40", "E2 coverage map build (10-min build, 20 MB cap); selector v1: T1 + T2 tiers, budget capper, LPT balancer; E3 evaluation vs ground truth", "v1 local score <= 250 s with 0 misses on practice set"],
    ["P3 Unseen Hardening", "Sun 02:40-10:40", "E4 synthetic unseen commits (mutation-generated, >= 50); T3 safety rules for conftest/fixture/docstring/import/packaging changes; margin tuning", "G2: miss rate <= 5% on synthetic set at budget; council memo 1"],
    ["P4 Economy & Freeze", "Sun 10:40-16:40", "E5 wall-clock compliance; CPU trim; map compression; worker-count sweep; sensitivity analysis; Gate G3 council + adversarial review; freeze", "G3: architecture frozen; tuning-only mode"],
    ["P5 Submission Lock", "Sun 16:40-21:00", "Best-candidate submission by 19:30 IST; buffer for rejects; repository hygiene (public, Dockerfile at top, <= 20 MB, no submodules/LFS); final ledger close-out", "Final submission accepted before 21:30 IST cutoff"],
  ]));
body.push(para("**Phase 0 (Ignition).** The starter kit is the single most valuable artifact of the whole sprint: a working selector, 30 labeled commits and the local scorer make everything downstream measurable. P0 does nothing clever - it proves the loop end-to-end, banks a leaderboard timestamp, and stands up the linux/amd64 parity container (docker run --platform linux/amd64) because the final evaluation runs on x86 hardware, not Apple Silicon. Tasks T-0.1 through T-0.5 in TASK_GRAPH."));
body.push(para("**Phase 1 (Ground Truth).** Every optimization later is judged by the local scorer, so P1 first proves the scorer is trustworthy: E0 requires it to reproduce the official 1614.1-second baseline within 2 percent. Then the 30 ground-truthed commits are turned into a permanent evaluation fixture: per-commit failing-test sets, per-commit change type (source-only, test-only, mixed, infrastructure), and measured full-suite cost per commit. Gate G1 is the sprint's only GO/NO-GO: if parity fails or the kit is unusable, the fallback is to improve the provided selector with file-level heuristics and keep submitting - a modest but safe position."));
body.push(para("**Phase 2 (Core Engine).** The coverage map pipeline is built and committed: run the suite under a tracer during build, encode per-test line sets compactly, verify build time under 10 minutes and repository under 20 MB (E2). Selector v1 implements T1 + T2 with the budget capper and LPT balancer. E3 evaluates v1 against the 30-commit ground truth; the phase target is a local score at or below 250 seconds with zero misses, which already lands in the leaderboard mid-band."));
body.push(para("**Phase 3 (Unseen Hardening).** The organizers state the final set includes change types not present in practice, so this phase manufactures that experience: generate 50+ synthetic commits by mutation (operator/constant edits, import deletions, docstring edits, fixture edits, conftest edits, comment-only edits), score the selector against the synthetic ground truth, and widen the T3 safety tier until the miss rate is at or below 5 percent while keeping the budget. Gate G2 also runs the first Council of Kangs memo on the architecture."));
body.push(para("**Phase 4 (Economy and Freeze).** With correctness demonstrated, P4 squeezes the economy: CPU profiling to stay under 15 seconds of selector CPU, map compression, worker-count sweep against the k* formula, and a sensitivity table showing how score moves with each hyperparameter. Gate G3 is the freeze: the adversarial reviewer's worst-case diff suite must pass, the Council memo must be answered, and after freeze only measured tuning is permitted."));
body.push(para("**Phase 5 (Submission Lock).** The best measured candidate is submitted no later than 19:30 IST, leaving two hours of buffer for rejects or rollbacks. Repository hygiene is re-verified against every submission rule, and the ledgers are closed with the final decision record."));

// ===== 9. AGENT ORGANIZATION AND GOVERNANCE =====
body.push(h1("9. Agent Organization and Governance"));
body.push(para("Mode 2 organizes the sprint as four senior roles directing three expert pods, with executors drawn from the activated skills. With a solo/duo human team plus AI agents, a role is a responsibility contract, not a headcount; one agent can hold two roles, but the adversarial reviewer must never be the same agent that produced the artifact under review."));
body.push(tCaption("Roles and mandates"));
body.push(mkTable([26, 44, 30],
  ["Role / pod", "Mandate", "Primary deliverables"],
  [
    ["Strategic Architect (senior)", "Owns this blueprint, gates and the GO/NO-GO calls; arbitrates cross-pod conflicts", "Gate decisions D-00xx; blueprint updates"],
    ["Research Lead (senior)", "Owns Mode 3 survey and the compliance argument; tracks Ekstazi/STARTS evidence", "RESEARCH_LEDGER entries with all seven fields"],
    ["Technical Decision Maker (senior)", "Owns architecture and hyperparameter policy; final say on code", "Selected architecture; tuning decisions"],
    ["Adversarial Reviewer (senior)", "Owns red-teaming: worst-case diffs, compliance audit, freeze review", "Attack suite; G2/G3 review memos"],
    ["Pod A: Maps & Statics", "Coverage/import/fixture map pipeline; compression; build-time budget", "Map builder; E2 report"],
    ["Pod B: Selector & Scheduler", "T1/T2/T3 implementation; budget capper; LPT balancer; output serializer", "Selector v1/v2; golden-file tests"],
    ["Pod C: Eval & Infra", "Local scorer parity; synthetic commit generation; CI; submission mechanics", "E0/E3/E4/E5 reports; hourly submissions"],
  ]));
body.push(para("The harness loop from Mode 5 - PLAN, DELEGATE, EXECUTE, TEST, OBSERVE, REVIEW, IMPROVE - governs every work item: no experiment's result is trusted until it appears in BENCHMARK_LEDGER with configuration, environment and numbers, and no code merges without a benchmark entry that justifies it. Governance state lives in five ledger files, delivered alongside this document and updated at every session boundary."));
body.push(tCaption("Governance ledgers"));
body.push(mkTable([26, 42, 32],
  ["Ledger", "File (delivered with this document)", "Owner / cadence"],
  [
    ["PROJECT_STATE", "governance/PROJECT_STATE.md", "Strategic Architect; every session end"],
    ["TASK_GRAPH", "governance/TASK_GRAPH.md", "All leads; on every task transition"],
    ["RESEARCH_LEDGER", "governance/RESEARCH_LEDGER.md", "Research Lead; per entry"],
    ["BENCHMARK_LEDGER", "governance/BENCHMARK_LEDGER.md", "Pod C; per experiment"],
    ["DECISION_LEDGER", "governance/DECISION_LEDGER.md", "Strategic Architect; per decision"],
  ]));
body.push(para("Branch policy: main is protected; each experiment runs in its own worktree or feature branch; only benchmark-verified changes merge to main; the submission tag is cut from main only after Gate G3. Every gate call and every boss-protocol merge is a DECISION_LEDGER entry, so the sprint's history remains auditable after the event."));

// ===== 10. POW EXPERIMENT PLAN =====
body.push(h1("10. Proof-of-Work Experiment Plan"));
body.push(para("The user's protocol forbids full development before a minimal feasibility proof. Six experiments cover the risk space; each has a pass threshold decided in advance, and each lands in BENCHMARK_LEDGER. E0 is the trust anchor for everything else - until the local scorer reproduces the official baseline, no optimization number means anything."));
body.push(tCaption("Experiments E0-E5 with acceptance thresholds"));
body.push(mkTable([10, 30, 34, 26],
  ["ID", "Question", "Method", "Acceptance"],
  [
    ["E0", "Does our local loop mirror the official evaluation?", "Run starter-kit selector through local scorer; compare against official 1614.1 s baseline", "Within 2% of 1614.1 s; environment parity documented"],
    ["E1", "What does the full suite actually cost per commit?", "Measure per-commit full-suite busiest-worker seconds on all 30 commits in the parity container", "Per-commit cost table recorded; sequential vs parallel processing semantics (OV-1) resolved"],
    ["E2", "Can the coverage map be built and shipped in budget?", "Build per-test line-coverage map during Docker build; compress; commit", "Build <= 10 min; repo <= 20 MB; map load < 3 s runtime"],
    ["E3", "Does selector v1 hit the mid-band with zero misses?", "T1+T2 tiers with budget capper; evaluate on 30-commit ground truth", "Local score <= 250 s; misses = 0"],
    ["E4", "Does the selector generalize to unseen change types?", "Generate >= 50 mutation-based synthetic commits (incl. comment-only, conftest, fixture, docstring edits); evaluate with T3 enabled", "Miss rate <= 5% at budget; per-change-type miss table recorded"],
    ["E5", "Does the whole batch fit the wall clock in final-like conditions?", "Run full 30-commit batch in linux/amd64 parity container, 2-core limit, user nobody, 64 MB /tmp", "Batch wall < 3 min with >= 20% headroom; CPU <= 15 s"],
  ]));
body.push(para("Gate G1 (hour 6) evaluates E0+E1: any failure triggers the documented fallback (improve the provided selector with file-level heuristics, keep submitting) rather than improvised heroics. E4's synthetic set also becomes the permanent regression suite for later hyperparameter changes, which is what makes Phase 4 tuning safe rather than speculative."));

// ===== 11. RISK REGISTER AND PRE-MORTEM =====
body.push(h1("11. Risk Register and Pre-mortem"));
body.push(para("The register below records the ten risks judged material to winning, with likelihood (L) and impact (I) on a High/Medium/Low scale, plus the pre-agreed mitigation. Every mitigation is a designed mechanism in earlier sections, not a promise."));
body.push(tCaption("Risk register"));
body.push(mkTable([30, 8, 8, 54],
  ["Risk", "L", "I", "Mitigation"],
  [
    ["Scoring semantics misread (e.g., commit processing order, CPU accounting)", "M", "H", "E0 parity against official 1614.1 s; conservative defaults until OV-1/OV-3 resolved; middle-of-3 variance ignored until E0 passes"],
    ["Unseen change types break selection (conftest, fixtures, docstrings, imports; organizers warn comment-only changes are not harmless)", "H", "H", "T3 safety rules; E4 mutation suite spanning those types; miss-rate gate at G2; never emit an empty selection for a non-empty diff"],
    ["Coverage map too large for the 20 MB repository cap", "M", "H", "Compressed encoding (delta+varint per test, then zlib); file-level granularity fallback; E2 measured before selector work starts"],
    ["3-minute batch wall exceeded at final scale (~45 commits)", "M", "H", "Per-commit budget capper (6.0 s busiest worker); E5 compliance run with 20% headroom; capper is a hard, tested path"],
    ["Apple Silicon versus linux/amd64 drift", "M", "M", "All measurements in --platform linux/amd64 parity container; M4 Pro used only for drafting and analysis"],
    ["Overfitting to the 30 practice commits", "M", "H", "Global-hyperparameter policy; synthetic-set validation (E4); simplicity bias in tier rules; no patch-keyed logic anywhere"],
    ["CPU seconds creep from map loading or diff parsing", "L", "M", "Maps preloaded once; O(1) intersections; CPU budget 15 s with profiling in P4"],
    ["Starter kit or submission pipeline unusable at hour N", "L", "H", "G0 requires a valid submission in the first 2 hours; hourly cadence keeps a banked best score at all times"],
    ["64 MB /tmp and read-only disk break test harness assumptions", "L", "M", "E5 runs as user nobody with the same ceilings; no temp-file strategy in the selector"],
    ["Time crunch: solo/duo team bandwidth", "M", "M", "Phase gates force sequencing; fallback positions defined per gate; nothing depends on heroic overnight work"],
  ]));
body.push(para("**Pre-mortem.** It is Sunday 21:00 IST and the final score disappoints. The three most probable causes, in order: (1) an unseen change type we never synthesized defeated the selector on the final set - answered by E4's breadth and the T3 tier; (2) the batch exceeded the wall clock because late tuning inflated selections - answered by the frozen budget cap and E5 headroom; (3) we burned the clock chasing the 24.7-second practice outlier and shipped a fragile selector - answered by Gate G3's freeze and the explicit decision that the final board, not the practice board, is the only scoreboard that pays."));

// ===== 12. BOSS-PROTOCOL INTEGRATION HOOKS =====
body.push(h1("12. Boss-Protocol Integration Hooks"));
body.push(para("The user stated that the boss's protocols and plans will arrive and be integrated with this blueprint. Rather than absorbing them ad hoc, three integration slots are reserved. Each incoming item is mapped into exactly one slot, evaluated against this document, and either merged (with a DECISION_LEDGER entry) or parked with a recorded reason. Nothing in the merge channel may violate a verified official rule; on any conflict, the precedence order is: verified official rules, then correctness-first conservatism, then speed, then everything else."));
body.push(tCaption("Integration slots for the boss's incoming material"));
body.push(mkTable([14, 40, 46],
  ["Slot", "What it receives", "Merge action"],
  [
    ["B1", "Boss's team roster, agent lineup, model access and budgets", "Instantiated into the Section 9 role table; adversarial reviewer assignment updated; Council of Kangs members fixed at Gate G2"],
    ["B2", "Boss's protocols, standing rules and quality bars", "Mapped onto the governance ledgers as overrides or additions; conflicts logged and resolved by the Section 12 precedence order"],
    ["B3", "Boss's plans, timelines and milestones", "Reconciled against the Section 8 phase table; any timing change re-derives the gate schedule and the submission cadence before adoption"],
  ]));
body.push(para("Merge procedure: (1) incoming material lands in the slot; (2) the Strategic Architect drafts the delta against this blueprint; (3) the Technical Decision Maker checks compliance (rules, anti-memorization, runtime ceilings); (4) the merged version is adopted by a DECISION_LEDGER entry and this document is reissued at the next version number. Until the boss material arrives, all three slots are empty and this blueprint is the single source of truth."));

// ===== 13. KICKOFF: NEXT ACTIONS IN ORDER =====
body.push(h1("13. Kickoff: Next Actions, One by One"));
body.push(para("The order below is deliberate: board presence first, oracle trust second, engine third, hardening fourth, freeze last. Each action names its expected output so completion is unambiguous."));
body.push(numbered("kick", "**Download and unpack the starter kit** (blast-radius-sample.tar.gz from the track page). Expected: working selector, 30 sample commits with failing-test ground truth, local scorer, tests.json."));
body.push(numbered("kick", "**Run the provided selector through the local scorer and submit it unchanged.** Expected: a valid practice-board entry within the first 2 hours (tie-break banked; G0 passed)."));
body.push(numbered("kick", "**Stand up the linux/amd64 parity container** (docker run --platform linux/amd64, 2-core limit, user nobody, 64 MB /tmp). Expected: E0 parity run reproducing the official baseline within 2%."));
body.push(numbered("kick", "**Initialize the five governance ledgers** (delivered with this document) and record D-0001/D-0002. Expected: PROJECT_STATE shows phase P1, TASK_GRAPH populated."));
body.push(numbered("kick", "**Run E1** and build the 30-commit ground-truth fixture with change-type labels. Expected: per-commit cost table; OV-1 and OV-2 resolved."));
body.push(numbered("kick", "**Build the coverage map pipeline (E2)**: tracer run at build time, compact encoding, committed map. Expected: build under 10 minutes, repository under 20 MB."));
body.push(numbered("kick", "**Implement selector v1 (T1 + T2, budget capper, LPT balancer) and run E3.** Expected: local score at or below 250 seconds, zero misses."));
body.push(numbered("kick", "**Generate the synthetic unseen-commit set and run E4 with the T3 safety tier.** Expected: at least 50 synthetic commits, miss rate at or below 5 percent, per-type miss table."));
body.push(numbered("kick", "**Convene Gate G2/G3 reviews**: Council of Kangs memo, adversarial worst-case diffs, compliance audit. Expected: freeze decision recorded; tuning-only mode."));
body.push(numbered("kick", "**Lock the final submission by 19:30 IST Sunday** with repository hygiene re-verified (public, Dockerfile at top, 20 MB cap, no submodules or LFS). Expected: accepted submission before the 21:30 IST cutoff."));

// ===== APPENDIX A: OPEN VERIFICATION REGISTER =====
body.push(h1("Appendix A. Open Verification Register"));
body.push(para("Items below are explicitly not treated as facts. Each has a resolution path; most close during Phases 0-1 from the starter kit's local scorer, which is the authoritative oracle we possess."));
body.push(tCaption("Open verification items"));
body.push(mkTable([12, 44, 44],
  ["ID", "Open item", "Resolution path"],
  [
    ["OV-1", "Whether commits in a batch are processed sequentially or in parallel (determines whether the 6.0 s/commit wall budget is per commit or pooled)", "Observe local scorer timing on the full batch in E1; derive budget accordingly"],
    ["OV-2", "Exact tests.json schema and test-number semantics (what counts as one test; how parametrized tests and subtests are numbered)", "Inspect starter kit in P0; validate output serializer against it"],
    ["OV-3", "Precise CPU-second accounting (whether decision-time pytest subprocess CPU is summed per process)", "Measure via local scorer with a deliberately test-running variant in P1; then keep decision-time execution disabled"],
    ["OV-4", "Whether the final's 4.5-minute batch and ~1.5x commit count imply a different per-commit budget", "Recompute Section 4 budget with final numbers; capper constant is parameterized for this"],
    ["OV-5", "Tie-break and rescore mechanics at the final (top-5 middle-of-5; within-1-second grouping)", "Read final rules text at submission time; no design dependency before Gate G3"],
  ]));

// ===== APPENDIX B: DELIVERED ARTIFACT INVENTORY =====
body.push(h1("Appendix B. Delivered Artifact Inventory"));
body.push(para("This blueprint ships as part of a governed artifact set under blast-radius-blueprint/. The document is the single source of truth until the boss-protocol slots receive material; the ledgers are the operating memory during the sprint; the scripts are the reproducible generators for the figures and this file."));
body.push(tCaption("Artifact inventory"));
body.push(mkTable([42, 58],
  ["Artifact", "Purpose"],
  [
    ["BLAST_RADIUS_Blueprint_and_Roadmap_v1.docx", "This document: verified baseline, architecture, roadmap, governance, experiments, risks"],
    ["governance/PROJECT_STATE.md", "Current phase, verified facts, open verifications, next actions"],
    ["governance/TASK_GRAPH.md", "Task DAG with owners, dependencies, statuses (T-0.1 ... T-5.3)"],
    ["governance/RESEARCH_LEDGER.md", "Mode 3 entries: Ekstazi, STARTS, prioritization, mutation testing, sqlglot notes"],
    ["governance/BENCHMARK_LEDGER.md", "Experiment schema and planned entries E0-E5 with acceptance thresholds"],
    ["governance/DECISION_LEDGER.md", "D-0001 track lock and subsequent gate decisions"],
  ]));

/*__CHAPTERS__*/

// ---------- Assembly ----------
const doc = new Document({
  creator: "Independent Technical Agent (Z.ai)",
  title: "Blast Radius - Master Blueprint & Sprint Roadmap",
  styles: {
    default: {
      document: {
        run: { font: EN, size: 24, color: P.body },
        paragraph: { spacing: { line: 312 } },
      },
      heading1: {
        run: { font: ENH, size: 32, bold: true, color: P.heading },
        paragraph: { spacing: { before: 360, after: 160, line: 312 }, outlineLevel: 0 },
      },
      heading2: {
        run: { font: ENH, size: 28, bold: true, color: P.heading },
        paragraph: { spacing: { before: 240, after: 120, line: 312 }, outlineLevel: 1 },
      },
    },
  },
  numbering: {
    config: [{
      reference: "kick",
      levels: [{
        level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 720, hanging: 360 } } },
      }],
    }],
  },
  sections: [
    { // Section 1: Cover (R1, margin 0, no footer/header)
      properties: {
        page: { size: { width: 11906, height: 16838 }, margin: { top: 0, bottom: 0, left: 0, right: 0 } },
      },
      children: buildCoverR1({
        title: "BLAST RADIUS",
        subtitle: "Master Blueprint, Engineering Protocol & Sprint Roadmap",
        englishLabel: "BUILDERS BUILDATHON 2026",
        metaLines: [
          "Track: RWX Blast Radius - Minimal Regression Test Selection",
          "Version 1.0 | Issued 2026-11-21 12:40 IST (07:10 UTC)",
          "Sprint window: 32 h 50 m to final cutoff - Sun Nov 22, 21:30 IST",
          "Prepared by: Independent Technical Agent (Z.ai)",
        ],
        footerLeft: "Builders Buildathon 2026 - RWX Blast Radius",
        footerRight: "Live sprint document v1.0",
        palette: P,
      }),
    },
    { // Section 2: Front matter - TOC, Roman numerals
      properties: {
        type: SectionType.NEXT_PAGE,
        page: {
          size: { width: 11906, height: 16838 },
          margin: { top: 1440, bottom: 1440, left: 1701, right: 1417 },
          pageNumbers: { start: 1, formatType: NumberFormat.UPPER_ROMAN },
        },
      },
      footers: { default: pageFooter() },
      children: [
        new Paragraph({
          alignment: AlignmentType.CENTER,
          spacing: { before: 480, after: 360 },
          children: [new TextRun({ text: "Table of Contents", bold: true, size: 32, color: P.heading, font: ENH })],
        }),
        new TableOfContents("Table of Contents", { hyperlink: true, headingStyleRange: "1-2" }),
        new Paragraph({
          spacing: { before: 200 },
          children: [new TextRun({
            text: "Note: This Table of Contents is generated via field codes. To ensure page number accuracy after editing, please right-click the TOC and select \"Update Field.\"",
            italics: true, size: 18, color: "888888", font: EN,
          })],
        }),
      ],
    },
    { // Section 3: Body - Arabic numerals from 1
      properties: {
        type: SectionType.NEXT_PAGE,
        page: {
          size: { width: 11906, height: 16838 },
          margin: { top: 1440, bottom: 1440, left: 1701, right: 1417 },
          pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL },
        },
      },
      headers: { default: pageHeader() },
      footers: { default: pageFooter() },
      children: body,
    },
  ],
});

Packer.toBuffer(doc).then((buf) => {
  fs.mkdirSync(require("path").dirname(OUT), { recursive: true });
  fs.writeFileSync(OUT, buf);
  console.log("WROTE", OUT, buf.length, "bytes; tables:", tableNo, "figures:", figNo);
});
