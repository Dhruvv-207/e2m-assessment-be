# Resume Fit Analyzer Backend (FastAPI)

This is the backend service for the **Resume Fit Analyzer** tool. It is built using Python's **FastAPI** web framework and integrates the **Gemini API** via the Google GenAI SDK to perform structural and semantic resume matching.

---

## 🛠️ Technology Stack
*   **FastAPI**: High-performance Python web framework for building APIs.
*   **Uvicorn**: Lightning-fast ASGI web server implementation.
*   **Google GenAI SDK**: Interfaces with `gemini-2.5-flash` to extract structured JSON analysis profiles.
*   **PyPDF**: Lightweight PDF parsing library to extract raw text from resumes.
*   **Pydantic / Pydantic Settings**: Data validation and secure configuration management.

---

## 📁 Project Directory Structure
```text
e2m-assessment-be/
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore configuration
├── requirements.txt      # Project Python dependencies
├── vercel.json           # Configuration for Vercel deployment
├── main.py               # Main app entrypoint (Uvicorn starter)
└── app/
    ├── __init__.py
    ├── config.py         # Loads settings from .env
    ├── api/
    │   ├── __init__.py
    │   └── router.py     # Declares /api/match and /api/health routes
    ├── schemas/
    │   ├── __init__.py
    │   └── match.py      # Structuring Pydantic models for Gemini output
    └── services/
        ├── __init__.py
        ├── parser.py     # PDF text extractor
        └── gemini.py     # Gemini structured API client
```

---

## 🚀 Local Installation & Setup

1.  **Navigate to the backend directory**:
    ```bash
    cd e2m-assessment-be
    ```

2.  **Create a Virtual Environment**:
    ```bash
    # On Windows
    py -m venv venv
    
    # On macOS/Linux
    python3 -m venv venv
    ```

3.  **Activate the Virtual Environment**:
    *   **PowerShell**:
        ```powershell
        .\venv\Scripts\Activate.ps1
        ```
    *   **Command Prompt**:
        ```cmd
        .\venv\Scripts\activate.bat
        ```
    *   **macOS/Linux**:
        ```bash
        source venv/bin/activate
        ```

4.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

5.  **Configure Environment Variables**:
    *   Copy `.env.example` to `.env`:
        ```bash
        cp .env.example .env
        ```
    *   Open `.env` and fill in your Gemini API key (obtain one from [Google AI Studio](https://aistudio.google.com/)):
        ```env
        GEMINI_API_KEY=your_gemini_api_key_starting_with_AQ
        ```

6.  **Run the FastAPI Server**:
    ```bash
    python main.py
    ```
    The server will start listening at **[http://127.0.0.1:8000](http://127.0.0.1:8000)**.

---

## 🔌 API Documentation & Endpoints

You can view the interactive Swagger API documentation directly at **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)** while the server is running.

### 1. Match Resume and Job Description
*   **URL**: `/api/match`
*   **Method**: `POST`
*   **Content-Type**: `multipart/form-data`
*   **Request Body**:
    *   `jd_text` (String, required): The target job description text.
    *   `resume_file` (UploadFile, optional): The candidate's resume (PDF).
    *   `resume_text` (String, optional): Plain copy-pasted resume text.
    *   *(Note: At least `resume_file` or `resume_text` must be provided).*
*   **Success Response (JSON)**:
    ```json
    {
      "score": 82,
      "matched_skills": [
        { "name": "React", "category": "Technical" }
      ],
      "missing_skills": [
        { "name": "TypeScript", "category": "Technical" }
      ],
      "explanation": "Markdown text evaluation...",
      "suggestions": [
        "Suggestion 1...",
        "Suggestion 2..."
      ]
    }
    ```

### 2. Health Check
*   **URL**: `/api/health`
*   **Method**: `GET`
*   **Success Response**: `{"status": "healthy"}`

---

## ☁️ Deployment on Vercel
This repository is pre-configured with a `vercel.json` file. 

To deploy using the Vercel CLI:
1.  Make sure you have Vercel CLI installed: `npm install -g vercel`
2.  Run:
    ```bash
    vercel
    ```
3.  Add the environment variable `GEMINI_API_KEY` with your AI Studio key in the Vercel Dashboard under **Project Settings > Environment Variables**.
