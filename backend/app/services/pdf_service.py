
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    HRFlowable,
    KeepTogether
)


DARK_BLUE = colors.HexColor("#183153")
ACCENT_BLUE = colors.HexColor("#2878B5")
LIGHT_BLUE = colors.HexColor("#EAF2F8")
TEXT_COLOR = colors.HexColor("#263238")
MUTED = colors.HexColor("#64748B")


def generate_pdf_report(report: dict) -> bytes:

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.65 * inch,
        leftMargin=0.65 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.7 * inch,
        title="DeepTrace Research Report",
        author="DeepTrace"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CoverTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=27,
        leading=34,
        textColor=DARK_BLUE,
        alignment=TA_CENTER,
        spaceAfter=15
    )

    subtitle_style = ParagraphStyle(
        "CoverSubtitle",
        parent=styles["Normal"],
        fontSize=11,
        leading=17,
        textColor=MUTED,
        alignment=TA_CENTER
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        textColor=DARK_BLUE,
        spaceBefore=15,
        spaceAfter=9
    )

    subheading_style = ParagraphStyle(
        "FindingHeading",
        parent=styles["Heading3"],
        fontSize=11,
        leading=15,
        textColor=ACCENT_BLUE,
        spaceBefore=8,
        spaceAfter=5
    )

    body_style = ParagraphStyle(
        "ReportBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=14,
        textColor=TEXT_COLOR,
        spaceAfter=7,
        splitLongWords=1
    )

    small_style = ParagraphStyle(
        "SmallText",
        parent=body_style,
        fontSize=8,
        leading=11,
        textColor=MUTED
    )

    story = []

    def add_text(value, style=body_style):
        safe_text = escape(str(value or ""))
        safe_text = safe_text.replace("\n", "<br/>")
        story.append(Paragraph(safe_text, style))

    def add_link(url, label="Open source"):
        safe_url = escape(str(url), {'"': "&quot;"})

        if not safe_url.startswith(("https://", "http://")):
            add_text(label)
            return

        story.append(
            Paragraph(
                f'<link href="{safe_url}" color="#2878B5">'
                f'<u>{escape(label)}</u></link>',
                body_style
            )
        )

    def add_section(title):
        story.append(Paragraph(escape(title), heading_style))
        story.append(
            HRFlowable(
                width="100%",
                thickness=0.8,
                color=LIGHT_BLUE,
                spaceAfter=9
            )
        )

    # -------------------------------------------------
    # COVER PAGE
    # -------------------------------------------------

    story.append(Spacer(1, 1.45 * inch))

    story.append(
        Paragraph("DEEPTRACE", title_style)
    )

    story.append(
        Paragraph(
            "WEB RESEARCH &amp; INTELLIGENCE PLATFORM",
            subtitle_style
        )
    )

    story.append(Spacer(1, 0.65 * inch))

    story.append(
        HRFlowable(
            width="65%",
            thickness=2,
            color=ACCENT_BLUE,
            hAlign="CENTER"
        )
    )

    story.append(Spacer(1, 0.5 * inch))

    story.append(
        Paragraph(
            "RESEARCH REPORT",
            ParagraphStyle(
                "CoverLabel",
                parent=subtitle_style,
                fontSize=14,
                textColor=DARK_BLUE
            )
        )
    )

    story.append(Spacer(1, 0.3 * inch))

    question = report.get("research_question", "Not provided")
    add_text(question, subtitle_style)

    story.append(Spacer(1, 0.7 * inch))

    stats = report.get("collection_statistics", {})

    cover_data = [
        ["TOTAL SOURCES", "EXTRACTED", "FAILED"],
        [
            str(stats.get("total_sources", 0)),
            str(stats.get("successfully_extracted", 0)),
            str(stats.get("failed_extractions", 0))
        ]
    ]

    cover_table = Table(
        cover_data,
        colWidths=[1.75 * inch] * 3,
        rowHeights=[0.35 * inch, 0.5 * inch]
    )

    cover_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_BLUE),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, 1), LIGHT_BLUE),
        ("TEXTCOLOR", (0, 1), (-1, 1), DARK_BLUE),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, 1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.white),
        ("INNERGRID", (0, 0), (-1, -1), 0.6, colors.white)
    ]))

    story.append(cover_table)

    story.append(Spacer(1, 1.1 * inch))

    story.append(
        Paragraph(
            "Generated by DeepTrace",
            subtitle_style
        )
    )

    story.append(PageBreak())

    # -------------------------------------------------
    # EXECUTIVE SUMMARY
    # -------------------------------------------------

    add_section("1. Executive Summary")

    add_text(report.get("executive_summary", ""))

    # -------------------------------------------------
    # COLLECTION STATISTICS
    # -------------------------------------------------

    add_section("2. Collection Statistics")

    statistics_data = [
        ["Metric", "Value"],
        ["Total sources", str(stats.get("total_sources", 0))],
        [
            "Successfully extracted",
            str(stats.get("successfully_extracted", 0))
        ],
        [
            "Failed extractions",
            str(stats.get("failed_extractions", 0))
        ]
    ]

    statistics_table = Table(
        statistics_data,
        colWidths=[3.5 * inch, 2.0 * inch]
    )

    statistics_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_BLUE),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white, LIGHT_BLUE
        ]),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("FONTSIZE", (0, 0), (-1, -1), 9)
    ]))

    story.append(statistics_table)

    # -------------------------------------------------
    # KEY FINDINGS
    # -------------------------------------------------

    add_section("3. Key Findings")

    findings = report.get("key_findings", [])

    if not findings:
        add_text("No candidate findings were extracted.")

    for index, finding in enumerate(findings, start=1):

        finding_parts = [
            Paragraph(
                f"Finding {index}",
                subheading_style
            ),
            Paragraph(
                escape(str(finding.get("finding", ""))),
                body_style
            ),
            Paragraph(
                "<b>Evidence:</b> "
                + escape(str(finding.get("evidence", ""))),
                body_style
            ),
            Paragraph(
                "<b>Source:</b> "
                + escape(str(finding.get("source_title", ""))),
                body_style
            ),
            Paragraph(
                "<b>Citation check:</b> "
                + escape(str(
                    finding.get("verification_status", "unknown")
                )),
                small_style
            )
        ]

        story.append(KeepTogether(finding_parts))

        add_link(finding.get("source_url", ""))
        story.append(Spacer(1, 8))

    # -------------------------------------------------
    # MISSING INFORMATION
    # -------------------------------------------------

    add_section("4. Missing Information")

    missing = report.get("missing_information", {})

    add_text(
        "Missing keywords: "
        + ", ".join(missing.get("missing_keywords", []))
    )

    add_text(
        "Missing dimensions: "
        + ", ".join(missing.get("missing_dimensions", []))
    )

    add_text(
        "Keyword coverage: "
        + str(missing.get("coverage_percentage", 0))
        + "%"
    )

    add_text(
        "Dimension coverage: "
        + str(missing.get("dimension_coverage_percentage", 0))
        + "%"
    )

    # -------------------------------------------------
    # POTENTIAL CONTRADICTIONS
    # -------------------------------------------------

    add_section("5. Potential Contradictions")

    contradictions = report.get("potential_contradictions", {})

    conflicts = contradictions.get("possible_conflicts", [])

    add_text(
        "Possible conflicts detected: "
        + str(contradictions.get("total_possible_conflicts", 0))
    )

    if not conflicts:
        add_text("No potential conflicts were detected.")

    for index, conflict in enumerate(conflicts, start=1):

        add_text(f"Potential conflict {index}", subheading_style)

        source_a = conflict.get("source_a", {})
        source_b = conflict.get("source_b", {})

        add_text("Source A: " + source_a.get("statement", ""))
        add_text("Source B: " + source_b.get("statement", ""))

        add_link(source_a.get("url", ""), "Open source A")
        add_link(source_b.get("url", ""), "Open source B")

    # -------------------------------------------------
    # CITATION VERIFICATION
    # -------------------------------------------------

    add_section("6. Citation Verification")

    citations = report.get("citation_verification", {})

    citation_data = [
        ["Metric", "Count"],
        [
            "Citations checked",
            str(citations.get("total_citations_checked", 0))
        ],
        [
            "Verified references",
            str(citations.get("verified_citations", 0))
        ],
        [
            "Unverified references",
            str(citations.get("unverified_citations", 0))
        ]
    ]

    citation_table = Table(
        citation_data,
        colWidths=[3.5 * inch, 2.0 * inch]
    )

    citation_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_BLUE),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("FONTSIZE", (0, 0), (-1, -1), 9)
    ]))

    story.append(citation_table)

    # -------------------------------------------------
    # REFERENCES
    # -------------------------------------------------

    add_section("7. References")

    references = report.get("references", [])

    if not references:
        add_text("No references available.")

    for reference in references:

        reference_number = reference.get("reference_id", "")
        reference_title = reference.get("title", "")
        reference_url = reference.get("url", "")

        add_text(
            f"[{reference_number}] {reference_title}"
        )

        add_link(reference_url)

        add_text(
            "Source quality score: "
            + str(reference.get("quality_score", 0)),
            small_style
        )

        story.append(Spacer(1, 7))

    # -------------------------------------------------
    # RESEARCH LIMITATIONS
    # -------------------------------------------------

    add_section("8. Research Limitations")

    for limitation in report.get("limitations", []):
        add_text("- " + limitation)

    story.append(Spacer(1, 12))

    add_text(
        "Important: Candidate findings and citation checks "
        "are rule-based. They do not independently establish "
        "factual accuracy or prove that every source supports "
        "the associated claim.",
        small_style
    )

    # -------------------------------------------------
    # PAGE NUMBER FOOTER
    # -------------------------------------------------

    def add_page_number(canvas, doc):
        canvas.saveState()

        page_width, _ = A4

        canvas.setStrokeColor(LIGHT_BLUE)
        canvas.line(
            0.65 * inch,
            0.52 * inch,
            page_width - 0.65 * inch,
            0.52 * inch
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)

        canvas.drawString(
            0.65 * inch,
            0.35 * inch,
            "DeepTrace | Research Report"
        )

        canvas.drawRightString(
            page_width - 0.65 * inch,
            0.35 * inch,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes
