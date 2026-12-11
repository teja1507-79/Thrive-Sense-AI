
# ThriveSense AI
### AI-Powered Student Wellbeing Screening and Guidance Platform

## 1. Project Overview

ThriveSense AI is an experimental student wellbeing screening platform that integrates machine learning, Explainable AI (XAI), and Gemini-powered AI guidance.

The platform aims to provide students with an accessible way to reflect on their wellbeing through a structured questionnaire and receive supportive, personalised recommendations.

It combines a trained Random Forest classification model with SHAP-based explanations and an AI-powered guidance workflow.

**Important:** ThriveSense AI is an educational screening project. It does not provide medical diagnoses or replace professional mental health assessment.

## 2. Key Features

- Student wellbeing questionnaire containing 39 questions.
- Machine learning-based screening using Random Forest.
- One-hot encoding for questionnaire responses.
- Prediction probability and screening classification.
- Explainable AI using SHAP.
- Gemini-powered personalised wellbeing guidance.
- Academic, lifestyle and social wellbeing recommendations.
- PDF screening report generation.
- Responsive web interface.
- Support information and appropriate disclaimers.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | User interface design |
| JavaScript | Frontend interactions |
| NumPy | Numerical operations |
| Pandas | Data processing |
| Scikit-learn | Machine learning |
| Joblib | Model and encoder loading |
| SHAP | Explainable AI |
| Google Gemini API | Personalised AI guidance |
| ReportLab | PDF report generation |

## 4. Project Architecture

The application follows this workflow:

1. Student opens the ThriveSense AI website.
2. Student completes the 39-question questionnaire.
3. Flask receives and validates the submitted responses.
4. The questionnaire responses are transformed using the saved one-hot encoder.
5. The Random Forest model generates a screening prediction.
6. SHAP calculates feature contributions to the prediction.
7. Gemini generates supportive personalised guidance.
8. The results page displays the prediction, explanations and recommendations.
9. The student can download a PDF screening report.

## 5. Project Structure

```text
ThriveSense-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── models/
│   ├── random_forest.joblib
│   └── onehot_encoder.joblib
│
├── src/
│   ├── agentic_ai.py
│   ├── model_service.py
│   ├── questionnaire.py
│   └── report_service.py
│
├── templates/
│   ├── index.html
│   ├── questionnaire.html
│   └── result.html
│
└── static/
    └── css/
        └── style.css
```

The `.env` file is used locally for API configuration and must not be shared publicly.

## 6. Installation and Setup

### Prerequisites

- Python 3.12 or a compatible Python version.
- pip package manager.
- Visual Studio Code (recommended).
- Google Gemini API key.

### Step 1: Open the project

Open the ThriveSense-AI project folder in Visual Studio Code.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure the Gemini API key

Create a `.env` file in the project root.

Add:

```env
GEMINI_API_KEY=your_actual_api_key
```

Replace the placeholder with your own API key.

Never publish or share this key.

### Step 6: Start the application

```bash
python app.py
```

### Step 7: Open the website

Visit:

http://127.0.0.1:5000

## 7. Application Routes

| Route | Function |
|---|---|
| `/` | Homepage |
| `/health` | Application health check |
| `/questionnaire` | Student wellbeing questionnaire |
| `/predict` | Processes responses and displays results |
| `/download-report` | Generates and downloads the PDF report |

## 8. Explainable AI

ThriveSense AI uses SHAP (SHapley Additive exPlanations) to explain the contribution of questionnaire features to the Random Forest model output.

Positive SHAP values push the model output towards class 1, while negative SHAP values push it away from class 1.

These contributions describe model behaviour and should not be interpreted as evidence of causation.

## 9. Gemini-Powered AI Guidance

The Agentic AI component integrates the Google Gemini API to generate supportive guidance using questionnaire responses, screening output and SHAP explanations.

The generated guidance is organised into:

- Academic and study guidance.
- Lifestyle and self-care guidance.
- Social and emotional wellbeing.
- Recommended next steps.
- Support information.

If the AI service is unavailable, the application provides fallback wellbeing suggestions.

## 10. PDF Report Generation

The platform uses ReportLab to generate a downloadable PDF report containing screening information, SHAP explanations, personalised guidance and relevant disclaimers.

## 11. Limitations and Responsible Use

- The system is experimental and intended for educational purposes.
- Model predictions are not medical diagnoses.
- Screening probabilities do not represent diagnostic certainty.
- SHAP values do not establish causal relationships.
- AI-generated recommendations may not be suitable for every individual.
- Professional support should be sought when needed.

## 12. Future Enhancements

Potential improvements include:

- Expanded model evaluation and validation.
- Additional student wellbeing datasets.
- Improved model performance monitoring.
- Multilingual guidance.
- Secure student accounts and consent management.
- Enhanced accessibility.
- Additional explainability and evaluation methods.

## 13. Project Conclusion

ThriveSense AI demonstrates how machine learning, Explainable AI and generative AI can be integrated into a student-focused wellbeing screening platform.

The project combines predictive modelling, transparent model explanations, personalised supportive recommendations and downloadable reporting in a unified web application.
