
from flask import Flask, render_template, jsonify, request, send_file

from src.questionnaire import QUESTIONNAIRE
from src.model_service import predict_student_wellbeing
from src.agentic_ai import generate_student_guidance
from src.report_service import generate_screening_report

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "message": "ThriveSense AI is running"
    })


@app.route("/questionnaire")
def questionnaire():
    return render_template(
        "questionnaire.html",
        questions=QUESTIONNAIRE
    )


@app.route("/predict", methods=["POST"])
def predict():
    answers = request.form.to_dict()

    # Check that all 39 questions have been answered.
    expected_ids = [q["id"] for q in QUESTIONNAIRE]

    missing = [
        question_id
        for question_id in expected_ids
        if not answers.get(question_id)
    ]

    if missing:
        return (
            "Please answer all questionnaire questions before submitting.",
            400
        )

    # Validate submitted answers.
    for question in QUESTIONNAIRE:
        question_id = question["id"]

        if answers[question_id] not in question["options"]:
            return (
                f"Invalid answer submitted for {question_id}.",
                400
            )

    try:
        # Original Random Forest prediction and SHAP explanations.
        result = predict_student_wellbeing(answers)

        # Gemini personalised wellbeing guidance.
        result["agentic_guidance"] = generate_student_guidance(
            answers,
            result
        )

        return render_template(
            "result.html",
            result=result,
            answers=answers
        )

    except Exception:
        app.logger.exception("Prediction failed")
        return (
            "An error occurred while generating your screening result. "
            "Please try again.",
            500
        )


@app.route("/download-report", methods=["POST"])
def download_report():
    try:
        answers = request.form.to_dict()

        # Original ML prediction and SHAP explanations.
        result = predict_student_wellbeing(answers)

        # Gemini personalised guidance.
        result["agentic_guidance"] = generate_student_guidance(
            answers,
            result
        )

        # Generate PDF report.
        pdf = generate_screening_report(result)

        return send_file(
            pdf,
            mimetype="application/pdf",
            as_attachment=True,
            download_name="ThriveSense_AI_Screening_Report.pdf"
        )

    except Exception:
        app.logger.exception("PDF report generation failed")
        return "Unable to generate report. Please try again.", 500


if __name__ == "__main__":
    app.run(debug=True)
