# 🍳 AI Recipe Creator

A web application built with **Streamlit** and **Google Gemini AI** that turns the ingredients you have in your kitchen into a practical, home-style recipe scaled to your exact serving size.

---

## ✨ Features

- **Ingredient-Based Recipe Generation:** Enter the ingredients you currently have (one per line), and Gemini generates a single, practical recipe tailored to them.
- **Automatic Serving Scaling:** Choose between **1 and 20 people**, and ingredient quantities are automatically adjusted.
- **Structured Recipe Output:** Generates a clear recipe with:
  - Recipe Name
  - Estimated Cooking Time
  - Servings
  - User Ingredients & Basic Additional Ingredients
  - Numbered Cooking Instructions
  - Chef Tip
- **Automatic Gemini Model Selection:** Discovers available Gemini models that support `generateContent` and prioritizes Flash models (`gemini-3.7-flash`, `gemini-3.6-flash`, `gemini-3.5-flash`, `gemini-3.1-flash-lite`, and other available Flash models).
- **Liquid Glass UI:** Custom dark-themed glassmorphism interface built with Streamlit HTML/CSS.

---

## 🛠️ Tech Stack

- **Frontend / App Framework:** [Streamlit](https://streamlit.io/)
- **AI SDK:** [Google GenAI (`google-genai`)](https://pypi.org/project/google-genai/)
- **Environment Management:** [python-dotenv](https://pypi.org/project/python-dotenv/)
- **Language:** Python

---

## 📁 Project Structure

```text
AI-Recipe-Creator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .gitignore          # Files and folders excluded from Git
├── .env                # Local environment variables (not committed)
└── README.md           # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd AI-Recipe-Creator
```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your Gemini API Key

Create a `.env` file in the root directory of the project and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

> **Note:** Never commit your `.env` file or share your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser (typically at `http://localhost:8501`).

---

## 🔒 Security

- API keys are loaded from `.env` using `python-dotenv`.
- `.env`, `.venv/`, and `__pycache__/` are listed in `.gitignore` so sensitive credentials and local environment files are not pushed to GitHub.
