
from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether
)


# --------------------------------------------------
# THRIVESENSE AI - PDF REPORT DESIGN
# --------------------------------------------------

DARK_GREEN = colors.HexColor("#123D35")
PRIMARY_GREEN = colors.HexColor("#247A63")
LIGHT_GREEN = colors.HexColor("#EAF4EF")
PALE_GREEN = colors.HexColor("#F5F9F6")
NAVY = colors.HexColor("#243B53")
TEXT = colors.HexColor("#344A45")
MUTED = colors.HexColor("#71817B")
BORDER = colors.HexColor("#DCE8E2")
WHITE = colors.white


def generate_screening_report(result):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=24 * mm,
        bottomMargin=22 * mm,
        title="ThriveSense AI - Student Wellbeing Report",
        author="ThriveSense AI"
    )

    styles = getSampleStyleSheet()

    # --------------------------------------------------
    # TEXT STYLES
    # --------------------------------------------------

    styles.add(ParagraphStyle(
        name="BrandTitle",
        fontName="Helvetica-Bold",
        fontSize=25,
        leading=30,
        textColor=DARK_GREEN,
        alignment=TA_CENTER,
        spaceAfter=3
    ))

    styles.add(ParagraphStyle(
        name="ReportSubtitle",
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=15,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="Confidential",
        fontName="Helvetica",
        fontSize=7.5,
        leading=10,
        textColor=MUTED,
        alignment=TA_CENTER
    ))

    styles.add(ParagraphStyle(
        name="SectionTitle",
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        textColor=DARK_GREEN,
        spaceBefore=16,
        spaceAfter=9
    ))

    styles.add(ParagraphStyle(
        name="BodyTextCustom",
        fontName="Helvetica",
        fontSize=9,
        leading=14,
        textColor=TEXT
    ))

    styles.add(ParagraphStyle(
        name="SmallText",
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=MUTED
    ))

    styles.add(ParagraphStyle(
        name="CardLabel",
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=11,
        textColor=MUTED
    ))

    styles.add(ParagraphStyle(
        name="CardValue",
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=DARK_GREEN
    ))

    styles.add(ParagraphStyle(
        name="ProbabilityValue",
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=23,
        textColor=PRIMARY_GREEN
    ))

    styles.add(ParagraphStyle(
        name="TableHeaderCustom",
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=11,
        textColor=WHITE
    ))

    styles.add(ParagraphStyle(
        name="TableBodyCustom",
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=TEXT
    ))

    styles.add(ParagraphStyle(
        name="DisclaimerCustom",
        fontName="Helvetica",
        fontSize=8,
        leading=12,
        textColor=TEXT
    ))

    story = []

    # --------------------------------------------------
    # 1. PROFESSIONAL HEADER
    # --------------------------------------------------

    header = Table(
        [[
            Paragraph(
                "THRIVESENSE AI",
                ParagraphStyle(
                    "HeaderBrand",
                    fontName="Helvetica-Bold",
                    fontSize=22,
                    textColor=WHITE,
                    alignment=TA_CENTER
                )
            )
        ]],
        colWidths=[174 * mm]
    )

    header.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_GREEN),
        ("BOX", (0, 0), (-1, -1), 0, DARK_GREEN),
        ("TOPPADDING", (0, 0), (-1, -1), 15),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 15),
    ]))

    story.append(header)
    story.append(Spacer(1, 12))

    story.append(Paragraph(
        "STUDENT WELLBEING SCREENING REPORT",
        styles["ReportSubtitle"]
    ))

    story.append(Paragraph(
        "CONFIDENTIAL | STUDENT ASSESSMENT",
        styles["Confidential"]
    ))

    story.append(Spacer(1, 10))

    story.append(HRFlowable(
        width="100%",
        thickness=1.2,
        color=PRIMARY_GREEN
    ))

    # --------------------------------------------------
    # 2. SCREENING SUMMARY
    # --------------------------------------------------

    story.append(Paragraph(
        "01. Screening Summary",
        styles["SectionTitle"]
    ))

    prediction = escape(str(
        result.get("prediction_label", "Not available")
    ))

    probability = float(
        result.get("positive_probability", 0)
    )

    if not 0 <= probability <= 100:
        raise ValueError("Invalid screening probability.")

    if prediction.lower() == "positive screening":
        result_color = colors.HexColor("#A35D22")
    else:
        result_color = DARK_GREEN

    result_style = ParagraphStyle(
        "ResultValue",
        parent=styles["CardValue"],
        textColor=result_color
    )

    summary_data = [[
        [
            Paragraph("SCREENING CLASSIFICATION", styles["CardLabel"]),
            Spacer(1, 5),
            Paragraph(prediction, result_style)
        ],
        [
            Paragraph("CLASS 1 PROBABILITY", styles["CardLabel"]),
            Spacer(1, 5),
            Paragraph(
                f"{probability:.2f}%",
                styles["ProbabilityValue"]
            )
        ]
    ]]

    summary_table = Table(
        summary_data,
        colWidths=[87 * mm, 87 * mm]
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREEN),
        ("BOX", (0, 0), (-1, -1), 0.8, BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.6, BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 13),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 13),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(summary_table)
    story.append(Spacer(1, 9))

    assessment_date = datetime.now().strftime("%d %B %Y")

    date_table = Table(
        [[
            Paragraph(
                f"<b>Assessment date:</b> {assessment_date}",
                styles["SmallText"]
            )
        ]],
        colWidths=[174 * mm]
    )

    date_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE_GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
    ]))

    story.append(date_table)

    # --------------------------------------------------
    # 3. SHAP EXPLANATION
    # --------------------------------------------------

    story.append(Paragraph(
        "02. Understanding Your Prediction",
        styles["SectionTitle"]
    ))

    story.append(Paragraph(
        "The following factors have the largest absolute SHAP "
        "contributions to the model output for this assessment.",
        styles["BodyTextCustom"]
    ))

    story.append(Spacer(1, 10))

    explanations = result.get("explanations", [])

    shap_data = [[
        Paragraph("FEATURE", styles["TableHeaderCustom"]),
        Paragraph("CONTRIBUTION", styles["TableHeaderCustom"]),
        Paragraph("DIRECTION", styles["TableHeaderCustom"])
    ]]

    for item in explanations[:5]:

        feature = escape(str(item.get("feature", "Unknown")))
        impact = float(item.get("impact", 0))

        if impact > 0:
            direction = "Towards class 1"
        elif impact < 0:
            direction = "Away from class 1"
        else:
            direction = "No contribution"

        shap_data.append([
            Paragraph(feature, styles["TableBodyCustom"]),
            Paragraph(f"{impact:.5f}", styles["TableBodyCustom"]),
            Paragraph(direction, styles["TableBodyCustom"])
        ])

    if len(shap_data) == 1:
        shap_data.append([
            Paragraph("No explanation available", styles["TableBodyCustom"]),
            "-",
            "-"
        ])

    shap_table = Table(
        shap_data,
        colWidths=[82 * mm, 38 * mm, 54 * mm],
        repeatRows=1
    )

    shap_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, PALE_GREEN]),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(shap_table)
    story.append(Spacer(1, 9))

    explanation_note = Table(
        [[
            Paragraph(
                "<b>Interpretation:</b> Positive SHAP contributions "
                "push the model output towards class 1, while negative "
                "contributions push it away from class 1. These are "
                "model associations, not evidence of causation.",
                styles["BodyTextCustom"]
            )
        ]],
        colWidths=[174 * mm]
    )

    explanation_note.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREEN),
        ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9)
    ]))

    story.append(explanation_note)

   
    # --------------------------------------------------
    # 4. AGENTIC AI PERSONALIZED WELLBEING GUIDANCE
    # --------------------------------------------------

    story.append(Paragraph(
        "03. Agentic AI - Personalised Wellbeing Guidance",
        styles["SectionTitle"]
    ))

    guidance = result.get("agentic_guidance", {})

    ai_status = guidance.get("status", "unavailable")

    if ai_status == "success":
        status_text = (
            "Personalised guidance generated using Gemini AI "
            "from the student's questionnaire responses, "
            "screening output and SHAP explanations."
        )
    else:
        status_text = (
            "The AI service was temporarily unavailable. "
            "The following general wellbeing suggestions "
            "are provided as an alternative."
        )

    status_box = Table(
        [[
            Paragraph(
                escape(status_text),
                styles["BodyTextCustom"]
            )
        ]],
        colWidths=[174 * mm]
    )

    status_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREEN),
        ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 3, PRIMARY_GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9)
    ]))

    story.append(status_box)
    story.append(Spacer(1, 10))

    # Personalised overview
    summary_text = str(
        guidance.get(
            "summary",
            "Focus on manageable actions that support your wellbeing."
        )
    )

    story.append(Paragraph(
        "Personalised Overview",
        styles["CardValue"]
    ))

    story.append(Spacer(1, 5))

    story.append(Paragraph(
        escape(summary_text),
        styles["BodyTextCustom"]
    ))

    story.append(Spacer(1, 12))

    # Guidance categories
    guidance_sections = [
        (
            "Academic and Study Guidance",
            "academic_guidance",
            [
                "Break large assignments into smaller manageable tasks.",
                "Discuss academic pressure with a faculty mentor."
            ]
        ),
        (
            "Lifestyle and Self-Care Guidance",
            "lifestyle_guidance",
            [
                "Maintain a regular sleep schedule.",
                "Include short breaks and physical activity."
            ]
        ),
        (
            "Social and Emotional Wellbeing",
            "social_guidance",
            [
                "Stay connected with people you trust.",
                "Consider contacting your college counsellor."
            ]
        ),
        (
            "Recommended Next Steps",
            "next_steps",
            [
                "Choose one manageable wellbeing action today.",
                "Seek qualified support if emotional difficulties persist."
            ]
        )
    ]

    for section_title, field_name, default_items in guidance_sections:

        story.append(Paragraph(
            escape(section_title),
            styles["CardValue"]
        ))

        story.append(Spacer(1, 5))

        items = guidance.get(field_name, [])

        if not isinstance(items, list):
            items = []

        # Use general suggestions if no valid items are available.
        if not items:
            items = default_items

        recommendation_rows = []

        for item in items[:5]:

            item_text = str(item).strip()

            if not item_text:
                continue

            recommendation_rows.append([
                Paragraph(
                    "<font color='#247A63'><b>+</b></font>",
                    styles["BodyTextCustom"]
                ),
                Paragraph(
                    escape(item_text),
                    styles["BodyTextCustom"]
                )
            ])

        if recommendation_rows:

            recommendation_table = Table(
                recommendation_rows,
                colWidths=[12 * mm, 162 * mm]
            )

            recommendation_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), PALE_GREEN),
                ("LINEBELOW", (0, 0), (-1, -2), 0.4, BORDER),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
            ]))

            story.append(recommendation_table)

        story.append(Spacer(1, 10))

    # Support information
    support_note = str(
        guidance.get(
            "support_note",
            "Seek support from a qualified mental health "
            "professional whenever needed."
        )
    )

    story.append(Paragraph(
        "Support Information",
        styles["CardValue"]
    ))

    story.append(Spacer(1, 5))

    support_box = Table(
        [[
            Paragraph(
                escape(support_note),
                styles["BodyTextCustom"]
            )
        ]],
        colWidths=[174 * mm]
    )

    support_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREEN),
        ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9)
    ]))

    story.append(support_box)


    # --------------------------------------------------
    # 5. IMPORTANT DISCLAIMER
    # --------------------------------------------------

    story.append(Paragraph(
        "04. Important Disclaimer",
        styles["SectionTitle"]
    ))

    disclaimer_text = (
        "ThriveSense AI is an experimental student wellbeing "
        "screening project based on machine learning. Its predictions "
        "are not medical diagnoses and cannot replace assessment by "
        "a qualified mental health professional. The displayed "
        "probability is a model estimate and should not be interpreted "
        "as diagnostic certainty. SHAP explanations describe model "
        "behaviour and do not establish the causes of an individual's "
        "mental health experiences. If you feel unsafe or experience "
        "suicidal thoughts, seek immediate support from a trusted person "
        "or qualified emergency service."
    )

    disclaimer_box = Table(
        [[
            Paragraph(
                escape(disclaimer_text),
                styles["DisclaimerCustom"]
            )
        ]],
        colWidths=[174 * mm]
    )

    disclaimer_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F1F4F7")),
        ("BOX", (0, 0), (-1, -1), 0.8, BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 3, PRIMARY_GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 11),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
    ]))

    story.append(disclaimer_box)

    # --------------------------------------------------
    # 6. PROFESSIONAL PAGE HEADER AND FOOTER
    # --------------------------------------------------

    def add_page_design(canvas, doc):

        canvas.saveState()

        page_width, page_height = A4

        # Top accent line
        canvas.setFillColor(PRIMARY_GREEN)
        canvas.rect(
            0,
            page_height - 5,
            page_width,
            5,
            fill=1,
            stroke=0
        )

        # Footer separator
        canvas.setStrokeColor(BORDER)
        canvas.setLineWidth(0.6)
        canvas.line(
            18 * mm,
            15 * mm,
            page_width - 18 * mm,
            15 * mm
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)

        canvas.drawString(
            18 * mm,
            10 * mm,
            "ThriveSense AI | Student Wellbeing Screening"
        )

        canvas.drawRightString(
            page_width - 18 * mm,
            10 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    # --------------------------------------------------
    # 7. BUILD PDF
    # --------------------------------------------------

    document.build(
        story,
        onFirstPage=add_page_design,
        onLaterPages=add_page_design
    )

    buffer.seek(0)

    return buffer
