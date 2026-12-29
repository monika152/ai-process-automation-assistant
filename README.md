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
### Automation Technology Comparison

- Compares automation technologies based on suitability.
- Evaluates advantages and limitations.
- Identifies integration requirements.
- Highlights licensing considerations.
- Presents recommendations in expandable technology cards.

### Official Documentation Retrieval

- Retrieves relevant technical documentation.
- Includes documentation sources for UiPath and Microsoft Power Automate.
- Displays documentation links and retrieved excerpts.
- Helps users investigate AI-generated recommendations.

### Evidence Matching

- Matches recommended technologies with retrieved documentation.
- Displays supporting documentation inside technology comparison cards.
- Identifies technologies without matching documentation.
- Clearly distinguishes source matching from technical claim verification.

### Implementation Recommendations

- Generates suggested implementation steps.
- Highlights technical dependencies.
- Identifies potential risks and limitations.
- Provides questions to clarify before implementation.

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

### 📁 Project Structure

```text
ai-process-automation-assistant/
├── app.py
├── assistant.py
├── config.py
├── documentation_catalog.py
├── documentation_search.py
├── evidence_validation.py
├── web_research.py
├── test_documentation.py
├── test_error_handling.py
├── test_search.py
├── requirements.txt
├── README.md
└── .gitignore
```

Local `.env` files contain secrets and are excluded from Git.

### ⚙️ Local Setup

**1. Clone the repository**

```bash
git clone https://github.com/monika152/ai-process-automation-assistant.git
cd ai-process-automation-assistant
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your Gemini API key**

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit this file to GitHub.

**5. Start the application**

```bash
streamlit run app.py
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