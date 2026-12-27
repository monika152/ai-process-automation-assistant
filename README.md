# 🤖 AI Process Automation Assistant

An AI-powered business process analysis and automation assessment tool built with Python, Google Gemini, and Streamlit.

## 🎯 Project Overview

The AI Process Automation Assistant helps organizations analyze manual business processes, identify automation opportunities, and estimate potential efficiency improvements.

It combines AI-generated process assessments with a financial calculator to support data-driven automation decisions.

## ✨ Key Features

### AI Process Analysis
- Analyzes natural-language business process descriptions
- Identifies manual and repetitive activities
- Recommends automation opportunities
- Suggests technologies such as UiPath, Power Automate, Make.com, Python, APIs, OCR, and AI
- Highlights risks and implementation considerations

### Automation Potential Assessment
- Generates an indicative automation score from 0 to 100
- Classifies automation potential as Low, Medium, or High
- Displays results in an interactive dashboard

### Financial Assessment
- Estimates monthly and annual time savings
- Calculates potential labor-cost savings
- Considers implementation and maintenance costs
- Calculates first-year ROI and estimated payback period

### Reporting
- Generates downloadable Markdown assessment reports
- Combines AI analysis and financial estimates

### Example Processes
- Invoice processing
- Customer order processing
- HR onboarding
- Custom business processes

## 🛠️ Technology Stack

- Python
- Google Gemini API
- Streamlit
- JSON
- python-dotenv

## 📁 Project Structure

```text
ai-process-automation-assistant/
│
├── app.py
├── assistant.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

The `.env` file contains local configuration and must not be committed to GitHub.

## ⚙️ Local Setup

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

5. Start the application:

```bash
streamlit run app.py
```

## 📊 Example Use Case

**Business Process:** Customer order processing

Employees receive customer orders by email, manually enter order details into Excel, check product availability in an ERP system, and send confirmation emails.

The assistant identifies automation opportunities, recommends suitable technologies, evaluates automation potential, and estimates possible financial benefits.

## ⚠️ Limitations

- AI-generated recommendations require human validation.
- Automation scores are indicative estimates.
- Financial calculations depend on user-provided assumptions.
- The application does not directly execute automation workflows.
- API availability and usage limits depend on the Gemini service.

## 👩‍💻 Author

Monika Singh

Automation & AI Specialist

Focus: Business Process Automation, RPA, AI, Python, and Digital Transformation.