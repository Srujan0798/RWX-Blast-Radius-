// Buildathon Track Selection Report - generator
// Skill-compliant docx-js build: R1 cover (DM-1 palette), 3-section numbering,
// TOC field, formal Profile-A typography, percentage-width tables.
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  ImageRun, PageBreak, Header, Footer, PageNumber, NumberFormat,
  AlignmentType, HeadingLevel, WidthType, BorderStyle, ShadingType,
  TabStopType, TabStopPosition, SectionType, TableOfContents,
  TableLayoutType,
} = require("docx");
const fs = require("fs");
const path = require("path");

const OUT = "/home/z/my-project/download/Buildathon_Track_Selection_Report.docx";
const BUILD = __dirname;

// ---------------- Palette (DM-1 Deep Cyan - AI / tech) ----------------
const PAL = {
  bg: "162235", coverAccent: "37DCF2",
  cover: { titleColor: "FFFFFF", subtitleColor: "B0B8C0", metaColor: "90989F", footerColor: "687078" },
  table: { headerBg: "1B6B7A", headerText: "FFFFFF", accentLine: "1B6B7A", innerLine: "C8DDE2", surface: "EDF3F5" },
  headingColor: "162235", body: "000000", secondary: "506070",
};

const NB = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const noBorders = { top: NB, bottom: NB, left: NB, right: NB };
const allNoBorders = { top: NB, bottom: NB, left: NB, right: NB, insideHorizontal: NB, insideVertical: NB };

// ---------------- Cover helpers (per design-system.md, English width) ----------------
function splitTitleLines(title, charsPerLine) {
  if (title.length <= charsPerLine) return [title];
  const breakAfter = new Set([..."-_\u2014\u2013\u00b7/:,; ", "\t"]);
  const lines = [];
  let remaining = title;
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
    const last = lines.pop();
    lines[lines.length - 1] += " " + last;
  }
  return lines;
}

// English adaptation: average latin char width ~ pt * 10.4 twips (CJK rule uses pt*20)
function calcTitleLayout(title, maxWidthTwips, preferredPt = 40, minPt = 24) {
  const charWidth = (pt) => pt * 10.4;
  const charsPerLine = (pt) => Math.floor(maxWidthTwips / charWidth(pt));
  let titlePt = preferredPt, lines;
  while (titlePt >= minPt) {
    const cpl = charsPerLine(titlePt);
    if (cpl < 2) { titlePt -= 2; continue; }
    lines = splitTitleLines(title, cpl);
    if (lines.length <= 3) break;
    titlePt -= 2;
  }
  if (!lines || lines.length > 3) {
    lines = splitTitleLines(title, charsPerLine(minPt));
    titlePt = minPt;
  }
  return { titlePt, titleLines: lines };
}

function calcCoverSpacing(params) {
  const { titleLineCount = 1, titlePt = 36, hasSubtitle = false, hasEnglishLabel = false,
    metaLineCount = 0, fixedHeight = 800, pageHeight = 16838, marginTop = 0, marginBottom = 0 } = params;
  const SAFETY = 1200;
  const usableHeight = pageHeight - marginTop - marginBottom - SAFETY;
  const titleHeight = titleLineCount * (titlePt * 23 + 200);
  const subtitleHeight = hasSubtitle ? (12 * 23 + 600) : 0;
  const englishLabelHeight = hasEnglishLabel ? (9 * 23 + 600) : 0;
  const metaHeight = metaLineCount * (10 * 23 + 100);
  const implicitParaHeight = 3 * 300;
  const contentHeight = titleHeight + subtitleHeight + englishLabelHeight + metaHeight + fixedHeight + implicitParaHeight;
  const remainingSpace = usableHeight - contentHeight;
  const safeRemaining = Math.max(remainingSpace, 400);
  const FOOTER_MIN = 800;
  const rawTop = Math.floor(safeRemaining * 0.45);
  const rawBottom = Math.floor(safeRemaining * 0.45);
  const bottomSpacing = Math.max(rawBottom, FOOTER_MIN);
  const topSpacing = Math.max(rawTop - Math.max(0, FOOTER_MIN - rawBottom), 400);
  const midSpacing = Math.max(safeRemaining - topSpacing - bottomSpacing, 0);
  return { topSpacing, midSpacing, bottomSpacing };
}

function buildCoverR1(config) {
  const P = config.palette;
  const padL = 1200, padR = 800;
  const availableWidth = 11906 - padL - padR - 300;
  const { titlePt, titleLines } = calcTitleLayout(config.title, availableWidth, 40, 24);
  const titleSize = titlePt * 2;
  const spacing = calcCoverSpacing({
    titleLineCount: titleLines.length, titlePt,
    hasSubtitle: !!config.subtitle, hasEnglishLabel: !!config.englishLabel,
    metaLineCount: (config.metaLines || []).length, fixedHeight: 400,
  });
  const accentLeft = { style: BorderStyle.SINGLE, size: 8, color: P.coverAccent, space: 12 };
  const children = [];
  children.push(new Paragraph({ spacing: { before: spacing.topSpacing } }));
  if (config.englishLabel) {
    children.push(new Paragraph({
      indent: { left: padL, right: padR }, spacing: { after: 500 },
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: P.coverAccent, space: 8 } },
      children: [new TextRun({ text: config.englishLabel.split("").join("  "), size: 18, color: P.coverAccent, font: { ascii: "Arial", eastAsia: "SimHei" }, characterSpacing: 40 })],
    }));
  }
  for (let i = 0; i < titleLines.length; i++) {
    children.push(new Paragraph({
      indent: { left: padL },
      spacing: { after: i < titleLines.length - 1 ? 100 : 300, line: Math.ceil(titlePt * 23), lineRule: "atLeast" },
      children: [new TextRun({ text: titleLines[i], size: titleSize, bold: true, color: P.cover.titleColor, font: { eastAsia: "SimHei", ascii: "Arial" } })],
    }));
  }
  if (config.subtitle) {
    children.push(new Paragraph({
      indent: { left: padL, right: padR }, spacing: { after: 800, line: 312 },
      children: [new TextRun({ text: config.subtitle, size: 24, color: P.cover.subtitleColor, font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }));
  }
  for (const line of (config.metaLines || [])) {
    children.push(new Paragraph({
      indent: { left: padL + 200, right: padR }, spacing: { after: 80 },
      border: { left: accentLeft },
      children: [new TextRun({ text: line, size: 22, color: P.cover.metaColor, font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }));
  }
  children.push(new Paragraph({ spacing: { before: spacing.bottomSpacing } }));
  children.push(new Paragraph({
    indent: { left: padL, right: padR },
    border: { top: { style: BorderStyle.SINGLE, size: 2, color: P.coverAccent, space: 8 } },
    spacing: { before: 200 },
    children: [
      new TextRun({ text: config.footerLeft || "", size: 16, color: P.cover.footerColor, font: { ascii: "Arial" } }),
      new TextRun({ text: "                                        ", size: 16, color: P.cover.footerColor }),
      new TextRun({ text: config.footerRight || "", size: 16, color: P.cover.footerColor, font: { ascii: "Arial" } }),
    ],
  }));
  return [new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: allNoBorders,
    rows: [new TableRow({
      height: { value: 16838, rule: "exact" },
      children: [new TableCell({
        shading: { type: ShadingType.CLEAR, fill: P.bg }, borders: noBorders,
        children,
      })],
    })],
  })];
}

// ---------------- Body block renderers ----------------
const EN_FONT = { ascii: "Times New Roman", eastAsia: "SimSun" };
const HEAD_FONT = { ascii: "Times New Roman", eastAsia: "SimHei" };

function heading1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    spacing: { before: 360, after: 160, line: 312 },
    children: [new TextRun({ text, bold: true, size: 32, color: PAL.headingColor, font: HEAD_FONT })],
  });
}
function heading2(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_2,
    spacing: { before: 240, after: 120, line: 312 },
    children: [new TextRun({ text, bold: true, size: 28, color: PAL.headingColor, font: HEAD_FONT })],
  });
}
function bodyPara(text, opts) {
  const o = opts || {};
  const runs = [];
  // Supports **bold** inline markers (converted to TextRuns; markers stripped)
  const parts = String(text).split("**");
  for (let i = 0; i < parts.length; i++) {
    if (parts[i] === "") continue;
    runs.push(new TextRun({ text: parts[i], bold: i % 2 === 1, size: 24, color: PAL.body, font: EN_FONT }));
  }
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    indent: o.noIndent ? undefined : { firstLine: 360 },
    spacing: { line: 312, after: 80 },
    children: runs,
  });
}
function notePara(text) {
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    spacing: { line: 312, before: 60, after: 120 },
    children: [new TextRun({ text, italics: true, size: 20, color: PAL.secondary, font: EN_FONT })],
  });
}
function tableTitle(text) {
  return new Paragraph({
    keepNext: true,
    spacing: { before: 160, after: 80, line: 312 },
    children: [new TextRun({ text, bold: true, size: 21, color: PAL.headingColor, font: EN_FONT })],
  });
}
function caption(text) {
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 60, after: 160, line: 312 },
    children: [new TextRun({ text, size: 20, color: PAL.secondary, font: EN_FONT })],
  });
}

function buildTable(spec) {
  const nCols = spec.header.length;
  const widths = spec.widths || spec.header.map(() => Math.floor(100 / nCols));
  const cellSize = spec.small ? 18 : 20;
  const headerRow = new TableRow({
    tableHeader: true, cantSplit: true,
    children: spec.header.map((h, i) => new TableCell({
      children: [new Paragraph({ spacing: { line: 276 }, children: [new TextRun({ text: h, bold: true, size: cellSize, color: PAL.table.headerText, font: EN_FONT })] })],
      shading: { type: ShadingType.CLEAR, fill: PAL.table.headerBg },
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      width: { size: widths[i], type: WidthType.PERCENTAGE },
    })),
  });
  const dataRows = spec.rows.map((row, ri) => new TableRow({
    cantSplit: true,
    children: row.map((cell, ci) => {
      const txt = (cell === undefined || cell === null || String(cell) === "NaN" || String(cell) === "undefined") ? "-" : String(cell);
      const isBold = spec.boldRows && spec.boldRows.includes(ri);
      return new TableCell({
        children: [new Paragraph({
          spacing: { line: 276 },
          children: [new TextRun({ text: txt, size: cellSize, bold: isBold, color: PAL.body, font: EN_FONT })],
        })],
        shading: (ri % 2 === 1) ? { type: ShadingType.CLEAR, fill: PAL.table.surface } : undefined,
        margins: { top: 50, bottom: 50, left: 100, right: 100 },
        width: { size: widths[ci], type: WidthType.PERCENTAGE },
      });
    }),
  }));
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    borders: {
      top: { style: BorderStyle.SINGLE, size: 4, color: PAL.table.accentLine },
      bottom: { style: BorderStyle.SINGLE, size: 4, color: PAL.table.accentLine },
      left: NB, right: NB,
      insideHorizontal: { style: BorderStyle.SINGLE, size: 1, color: PAL.table.innerLine },
      insideVertical: NB,
    },
    rows: [headerRow, ...dataRows],
  });
}

function renderBlocks(blocks) {
  const out = [];
  for (const b of blocks) {
    if (b.t === "h1") out.push(heading1(b.x));
    else if (b.t === "h2") out.push(heading2(b.x));
    else if (b.t === "p") out.push(bodyPara(b.x));
    else if (b.t === "note") out.push(notePara(b.x));
    else if (b.t === "table") { out.push(tableTitle(b.title)); out.push(buildTable(b)); if (b.after) out.push(notePara(b.after)); else out.push(new Paragraph({ spacing: { after: 120 }, children: [] })); }
    else if (b.t === "img") {
      const buf = fs.readFileSync(path.join(BUILD, b.path));
      const w = b.w || 1520, h = b.h || 600;
      const dispW = 560, dispH = Math.round(dispW * h / w);
      out.push(new Paragraph({
        alignment: AlignmentType.CENTER, spacing: { before: 120, after: 40 },
        children: [new ImageRun({ data: buf, transformation: { width: dispW, height: dispH }, type: "png" })],
      }));
      if (b.caption) out.push(caption(b.caption));
    }
  }
  return out;
}

// ---------------- Content ----------------
const { PRE, SEC_A } = require("./content1.js");
const { SEC_B } = require("./content2.js");

const coverConfig = {
  title: "Buildathon 2026 Track Selection Report",
  subtitle: "Independent multi-agent investigation of the three candidate tracks: RWX Blast Radius, Databricks Shopping Sessions, and Builders Mech Royale",
  englishLabel: "AGENT INTELLIGENCE",
  metaLines: [
    "Event: Builders Buildathon 2026, Ohio State University",
    "Decision window: 2026-11-21 to 2026-11-22, 16:00 UTC cutoff",
    "Primary selection: RWX - Blast Radius",
    "Backup selection: Databricks - Shopping Sessions",
    "Prepared by: Council intelligence agent under the seven-mode protocol",
  ],
  footerLeft: "BUILDERS BUILDATHON 2026",
  footerRight: "2026-11-21",
};

const pageNumFooter = () => new Footer({
  children: [new Paragraph({
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "808080", font: EN_FONT })],
  })],
});
const docHeader = () => new Header({
  children: [new Paragraph({
    alignment: AlignmentType.CENTER, spacing: { after: 60 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 2, color: PAL.table.innerLine, space: 4 } },
    children: [new TextRun({ text: "Buildathon 2026 - Track Selection Report", size: 18, color: "808080", font: EN_FONT })],
  })],
});

const pgSize = { width: 11906, height: 16838 };
const pgMargin = { top: 1440, bottom: 1440, left: 1701, right: 1417 };

const bodyChildren = [
  ...renderBlocks(PRE),
  ...renderBlocks(SEC_A),
  ...renderBlocks(SEC_B),
];

const doc = new Document({
  styles: {
    default: {
      document: {
        run: { font: EN_FONT, size: 24, color: PAL.body },
        paragraph: { spacing: { line: 312 } },
      },
      heading1: { run: { font: HEAD_FONT, size: 32, bold: true, color: PAL.headingColor }, paragraph: { spacing: { before: 360, after: 160, line: 312 } } },
      heading2: { run: { font: HEAD_FONT, size: 28, bold: true, color: PAL.headingColor }, paragraph: { spacing: { before: 240, after: 120, line: 312 } } },
    },
  },
  sections: [
    { // Section 1: Cover
      properties: { page: { size: pgSize, margin: { top: 0, bottom: 0, left: 0, right: 0 } } },
      children: buildCoverR1({ ...coverConfig, palette: PAL }),
    },
    { // Section 2: Front matter (TOC) - Roman numerals
      properties: {
        type: SectionType.NEXT_PAGE,
        page: { size: pgSize, margin: pgMargin, pageNumbers: { start: 1, formatType: NumberFormat.UPPER_ROMAN } },
      },
      footers: { default: pageNumFooter() },
      children: [
        new Paragraph({
          alignment: AlignmentType.CENTER,
          spacing: { before: 480, after: 200 },
          children: [new TextRun({ text: "Table of Contents", bold: true, size: 32, font: HEAD_FONT, color: PAL.headingColor })],
        }),
        // Refresh hint ABOVE the field: keeps it on the TOC page (the 23-entry
        // field fills the rest of the page, so a hint after the field would
        // spill onto a near-blank page).
        new Paragraph({
          spacing: { after: 240 },
          children: [new TextRun({
            text: "Note: This Table of Contents is generated via field codes. To ensure page number accuracy after editing, please right-click the TOC and select \"Update Field.\"",
            italics: true, size: 18, color: "888888", font: EN_FONT,
          })],
        }),
        new TableOfContents("Table of Contents", { hyperlink: true, headingStyleRange: "1-2" }),
        // No trailing PageBreak: Section 3 uses SectionType.NEXT_PAGE, and a
        // PageBreak here would create a double break / blank page (postcheck rule).
      ],
    },
    { // Section 3: Body - Arabic numerals from 1
      properties: {
        type: SectionType.NEXT_PAGE,
        page: { size: pgSize, margin: pgMargin, pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL } },
      },
      headers: { default: docHeader() },
      footers: { default: pageNumFooter() },
      children: bodyChildren,
    },
  ],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(OUT, buf);
  console.log("WROTE", OUT, buf.length, "bytes");
});
