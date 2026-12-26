# DeepTrace — Autonomous Web Research & Intelligence Platform

DeepTrace is a web-based research platform that helps users investigate questions by searching for relevant websites, extracting available content, and presenting structured research results.

It provides research history and saved reports using MongoDB Atlas.

**Known-good deployment version:** `6bc1c7f`

---

## 1. Project Overview

Researching a topic manually can involve visiting many websites, collecting information, comparing evidence and organizing findings.

DeepTrace simplifies this workflow through a web-based research platform.

Users can enter a research question, select the maximum number of sources and start the research process. The backend attempts to retrieve relevant websites, extract their content and generate a structured research result.

Research history and saved reports can be accessed later.

<img width="1920" height="1114" alt="Screenshot 2026-12-26 064211" src="https://github.com/user-attachments/assets/625f51c6-ded5-4a37-8736-52b62a895036" />


## 2. Key Features

- Research using a natural-language question.
- Select maximum sources: 5, 10, 15 or 20.
- Retrieve relevant website URLs through available search providers.
- Extract content from accessible websites.
- Display collected sources and extracted information.
- Present claims and supporting evidence.
- Identify missing information.
- Detect possible contradictions using the implemented checker.
- Maintain research history.
- Save and access research reports.
- Delete previous history and saved reports.

**Note:** Search results depend on external provider availability. Websites may block automated access or fail during extraction. DeepTrace does not guarantee that every requested source will be retrieved.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Frontend development/build | Vite |
| Backend | Python |
| Backend framework | FastAPI |
| API server | Uvicorn |
| Database | MongoDB Atlas |
| Search | Available external search providers |
| Content extraction | Trafilatura |
| HTTP requests | Requests |
| PDF processing | PyMuPDF |
| Version control | Git and GitHub |
| Frontend hosting | Vercel |
| Backend hosting | Render |

Docker is not required.

## 4. System Architecture

```text
             USER
               |
               v
       React + Vite Frontend
               |
               | HTTP API Requests
               v
        Python FastAPI Backend
               |
       +-------+-------+
       |               |
       v               v
 Search Providers   Website Extraction
       |               |
       +-------+-------+
               |
               v
       Research Processing
               |
       +-------+-------+
       |               |
       v               v
  Research Results   MongoDB Atlas
                         |
                  +------+------+
                  |             |
                  v             v
             Research       Saved
              History       Reports
```

### How the system works

1. The user enters a research question.
2. React sends the question to the FastAPI backend.
3. The backend attempts to retrieve relevant websites.
4. Available website content is extracted.
5. The research workflow processes the collected information.
6. Structured results are returned to the frontend.
7. Research history is stored in MongoDB.
8. The user can save a research report separately.

## 5. Project Structure

```text
DeepTrace/
│
├── backend/
│   └── Application backend modules
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── App.css
│   ├── package.json
│   └── index.html
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

The exact repository may contain additional backend modules and files. Keep the complete downloaded project structure.

## 6. Requirements

Install the following software:

- Python 3.14.2
- Node.js LTS
- npm
- Git
- Visual Studio Code
- MongoDB Atlas account
- Google Chrome or another modern browser

## 7. Installation and Setup

### Step 1: Download the project

Clone the repository:

```bash
git clone https://github.com/chintalapudi-sriharsha/DeepTrace.git
cd DeepTrace
```

To use the known-good version:

```bash
git checkout 6bc1c7f
```

Alternatively, download the ZIP from GitHub and extract it.

### Step 2: Create the Python environment

Open PowerShell in the project root.

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the backend dependencies:

```powershell
pip install -r requirements.txt
```

### Step 3: Configure MongoDB Atlas

1. Create or sign in to MongoDB Atlas.
2. Create a database user.
3. Open Database → Connect → Drivers.
4. Copy the MongoDB connection string.
5. Create a `.env` file in the project root.

Add:

```env
MONGODB_URI=your_mongodb_connection_string
MONGODB_DATABASE=deeptrace
```

Replace the example connection string with your actual MongoDB Atlas connection string.

Do not upload `.env` to GitHub.

### Step 4: Start the backend

Run:

```powershell
python -m uvicorn main:app --reload
```

Backend address:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

Keep this terminal running.

### Step 5: Install frontend dependencies

Open a second terminal.

```powershell
cd frontend
npm install
```

### Step 6: Start the frontend

```powershell
npm run dev
```

Open the local frontend:

```text
http://localhost:5173
```

The backend and frontend must both be running for local research functionality.

## 8. Frontend and Backend Connection

The frontend uses an environment-based API URL.

In `frontend/src/App.jsx`:

```javascript
const API =
  import.meta.env.VITE_API_URL ||
  "http://127.0.0.1:8000";
```

For local development, the fallback URL is used.

For production, configure this Vercel environment variable:

```env
VITE_API_URL=https://deeptrace-backend-eh16.onrender.com
```

Vite environment variables are applied during the build. Redeploy the frontend after changing this setting.

### CORS Configuration

The FastAPI backend must allow the frontend domain.

Example:

```python
allow_origins=[
    "http://localhost:5173",
    "https://YOUR-VERCEL-PRODUCTION-DOMAIN",
]
```

Use the actual Vercel production domain assigned to your project.

## 9. API Examples

API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

### A. Start a research request

Endpoint:

```http
POST /research
```

Example JSON:

```json
{
  "question": "Applications of deep learning in healthcare",
  "max_sources": 5
}
```

PowerShell example:

```powershell
$body = @{
    question = "Applications of deep learning in healthcare"
    max_sources = 5
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/research" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### B. View research history

```http
GET /history
```

PowerShell:

```powershell
Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/history"
```

### C. View saved reports

```http
GET /reports
```

PowerShell:

```powershell
Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/reports"
```

### D. Save a research report

```http
POST /reports/save/{research_id}
```

Use the research ID returned from a completed research request.

### Other available endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| GET | `/info` | Backend information |
| POST | `/research` | Research workflow |
| GET | `/search` | Search endpoint |
| POST | `/research/pdf` | PDF research |
| GET | `/history` | List history |
| GET | `/history/{research_id}` | Open research |
| DELETE | `/history/{research_id}` | Delete history |
| POST | `/reports/save/{research_id}` | Save report |
| GET | `/reports` | List reports |
| GET | `/reports/{report_id}` | Open report |
| DELETE | `/reports/{report_id}` | Delete report |

Check `/docs` for the exact parameters and response schemas.

## 10. Example Usage

Example research question:

```text
What are the recent applications of deep learning
in medical image analysis?
```

Workflow:

1. Open DeepTrace.
2. Enter the research question.
3. Select 5 sources.
4. Click Start Research.
5. Wait for the research response.
6. Review the available sources and analysis.
7. Open Research History to access previous research.
8. Click Save Research Report to save a report.
9. Open Saved Reports to access it later.

### Understanding the result

- **Sources collected:** Number of sources returned by the research workflow.
- **Successfully extracted:** Number of sources from which content was extracted.
- **Claims and evidence:** Claims and their associated evidence.
- **Missing information:** Keywords or dimensions identified as missing.
- **Potential contradictions:** Possible conflicts identified by the implemented checker.

These outputs depend on the information successfully retrieved and processed.

## 11. Deployment

DeepTrace uses three separate cloud services.

### GitHub

Stores the source code and version history.

Repository:

https://github.com/chintalapudi-sriharsha/DeepTrace

### Render — Backend

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Configure the MongoDB environment variables in Render's Environment settings.

Backend:

https://deeptrace-backend-eh16.onrender.com

### Vercel — Frontend

Root directory:

```text
frontend
```

Build command:

```bash
npm run build
```

Output directory:

```text
dist
```

Environment variable:

```env
VITE_API_URL=https://deeptrace-backend-eh16.onrender.com
```

Redeploy after changes.

## 12. Troubleshooting

| Problem | Possible solution |
|---|---|
| Could not import module `main` | Run Uvicorn from the project root. |
| Failed to fetch locally | Check that the backend is running. |
| Failed to fetch online | Check API URL, Render status and CORS. |
| Frontend calls localhost online | Check Vercel `VITE_API_URL` and redeploy. |
| First request is slow | Render free services may wake after inactivity. |
| MongoDB connection error | Check URI, credentials and Atlas network access. |
| History is empty | Check database connection and selected database. |
| Search providers unavailable | External providers may be unavailable or blocked. |
| Saved reports are empty | Complete research and use Save Research Report. |

### Search failure versus zero results

**Zero results:** Search completed but no matching websites were returned.

**Search failure:** Search providers could not be reached or all provider attempts failed.

An HTTP `200 OK` response does not guarantee that external search succeeded.

## 13. Security

- Never upload `.env` to GitHub.
- Never expose MongoDB credentials.
- Keep database passwords private.
- Configure MongoDB Atlas Network Access carefully.
- Store production credentials in hosting environment variables.
- Avoid committing sensitive configuration files.

## 14. Future Development

Possible areas for future development include:

- Improved search-provider reliability.
- Better source extraction and validation.
- More detailed evidence evaluation.
- Improved research report presentation.
- Better error reporting and monitoring.
- Additional export formats.

These are potential improvements, not claims about currently implemented functionality.

## 15. Known-Good Version

The following commit is the verified deployment baseline to use as a recovery reference:

```text
Repository: chintalapudi-sriharsha/DeepTrace
Branch: main
Commit: 6bc1c7f
Message: Fix frontend backend deployment connection
```

If a future code upgrade breaks the application, this commit can be used as the known-good reference.

## 16. Project Summary

DeepTrace provides a structured web research workflow using React, FastAPI and MongoDB Atlas.

It combines web search, website content extraction, research processing, evidence presentation, research history and report storage in one application.

**Repository:**  
https://github.com/chintalapudi-sriharsha/DeepTrace

**Backend API:**  
https://deeptrace-backend-eh16.onrender.com/docs

**Project:** DeepTrace — Autonomous Web Research & Intelligence Platform


