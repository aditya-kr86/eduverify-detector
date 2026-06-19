# 🛡️ EduVerify Pro: Advanced Misinformation Analysis Engine

EduVerify Pro is an advanced, production-ready media literacy application built for students. Utilizing **Streamlit** for a high-performance analytical dashboard and the **Google Gemini API** with **Structured JSON Schema Outputs**, the system evaluates news articles, URLs, and image screenshots to detect logical fallacies, systemic biases, and generate objective summaries.

---

## 🚀 Key Features

* **Multi-Module Architecture:** Complete separation of concerns across web scraping, image processing, AI orchestration, and interface layout layers.
* **Structured AI Validation:** Uses Pydantic data schemas forced onto the `gemini-2.5-flash` engine to guarantee perfectly predictable, non-breaking JSON responses.
* **Multimodal Ingestion Pipeline:** Accepts links (auto-scraping core text via `BeautifulSoup`), raw copy-pasted blocks, or direct screenshots of unverified social media posts.
* **Built-in Media Literacy Education:** Provides students with contextual, actionable structural explanations on *how* to spot rhetorical manipulation tactics in the future.
* **Secure Environment Configuration:** Safeguards secrets natively using isolated `.env` infrastructure components.

---

## 📂 Project Directory Structure

```text
eduverify-detector/
│
├── app.py                 # Main Streamlit Dashboard Interface (UI Controller)
├── requirements.txt       # Unified Python dependencies
├── .env                   # Local secure API keys (Ignored by Git)
│
└── src/                   # Core Analytical Package modules
    ├── __init__.py        # Packages initializer exposure
    ├── config.py          # Pydantic JSON structure maps and environment loading
    ├── gemini_engine.py   # Google GenAI model interfaces and configurations
    ├── scraper.py         # Resilient boilerplate HTML body extraction engine
    └── ocr_processor.py   # PIL multi-format screenshot buffer cleaners

```

---

## 🛠️ Installation & Setup

### 1. Clone & Navigate to Project Workspace

```bash
git clone https://github.com/aditya-kr86/eduverify-detector.git
cd "eduverify-detector"

```

### 2. Establish and Initialize Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

```

### 3. Install Module Dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure Environment Variables

Create a file named `.env` in the root folder of your project workspace and mount your Gemini API credentials:

```env
GEMINI_API_KEY=AIzaSyYourActualGoogleGeminiAPIKeyHere

```

### 5. Launch the Framework Run

```bash
streamlit run app.py

```

## 🧪 Testing and Verification Sandbox

The repository includes a decoupled testing sandbox to evaluate your data pipelines against deterministic criteria.

### Sandbox Component Structure

```text
testing-sandbox/
├── index.html             # One-click clipboard link manager landing page
├── true-news-test.html    # Control page (Objective journalism simulation)
└── fake-news-test.html    # Variable page (Conspiracy and fallacy engine matrix)

```

### Executing Verification Runs

1. Open `testing-sandbox/index.html` in any web browser or deploy it to a static provider (e.g., GitHub Pages).
2. Click the **📋 Copy Link** button on either test card to automatically capture the absolute URL route into your clipboard.
3. Paste the generated reference path link directly into **Tab 1 (Scan URL)** of your running Streamlit Dashboard application.
4. Verify the matrix evaluation returns a lower score index and mapped logical extraction objects for the `fake-news-test.html` page, and a high reliability quotient for the `true-news-test.html` page.