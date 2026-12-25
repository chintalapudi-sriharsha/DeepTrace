STEP 1:1️⃣
 create a folder in c drive:
-->in search file type code .
create a folder backend,frontend files:.gitignore,main.py,project_notes_md.

OPEN TERMINAL IN VSCODE
--> Get-Location  E.G.,  C:\DeepTrace  1️⃣

-->Get-Location	:Checks the current project folder.

-->python --version	:Checks whether Python is installed and shows its version.1️⃣

-->python -m pip --version :Checks whether pip is available to install Python packages.1️⃣

-->git --version :	Checks whether Git is installed.1️⃣

-->Get-ChildItem -Force	:Checks the files and folders in DeepTrace.1️⃣

Step 2: 2️⃣
Creating a Python Virtual Environment — Simple English
1. Command: python -m venv .venv   2️⃣
- Meaning: Creates a separate Python environment for the DeepTrace project.
- Why do we use it? So the packages installed for DeepTrace do not interfere with other Python projects.
- Example: Like keeping each subject's books in a separate bag.

2. Activation command: .\.venv\Scripts\Activate.ps1  2️⃣
- Meaning: Activates the virtual environment.
- Why do we use it? So the commands we run use DeepTrace's separate Python environment.
- How do we know it worked? You should see (.venv) at the beginning of the terminal prompt.

.\.venv\Scripts\Activate.ps1
Purpose:
This command activates the Python virtual environment created inside C:\DeepTrace.
Explanation of Each Part:

Part	        Explanation
.	            Refers to the current directory when used as part of .\.
\	            Separates folder names in a Windows path.
.venv	        The folder containing your Python virtual environment.
Scripts	        Contains the environment's executable files and scripts.
Activate.ps1	A PowerShell script that activates the environment.

In Simple Words:
You are telling PowerShell to activate the Python environment stored in your DeepTrace project folder.

--> Understanding (.venv) PS C:\DeepTrace>

After running the activation command successfully, you may see this in your VS Code terminal:
PowerShell Terminal:
(.venv) PS C:\DeepTrace>

each part specific meaning:
(.venv) — Virtual Environment Activated

This indicates that your .venv environment is active in the current terminal session. Python and pip commands should now use that environment.

PS — PowerShell

This tells you that the terminal is running PowerShell, the command-line shell you are using in VS Code.

C:\DeepTrace — Current Directory

This shows that your terminal is currently working inside the DeepTrace project folder on your C drive.

3️⃣**Step 3: Verifying Python and pip**

**Commands:**
- `python --version`
- `python -m pip --version`

**Purpose:** Checks that Python and pip are available inside the virtual environment.

STEP 4:create file .gitignore   paste this 4️⃣
.venv/
__pycache__/
*.py[cod]
.env

-->## 1. `.venv/` — Ignore the virtual environment

- `.venv` contains Python and the packages installed for your DeepTrace project.
- Other developers can create their own virtual environment.
- Ignoring it keeps your GitHub repository smaller and cleaner.

## 2. `__pycache__/` — Ignore Python cache folders

- Python automatically creates this folder when running code.
- It stores temporary files that help Python run code faster.
- These files can be created again, so there is no need to upload them to GitHub.

## 3. `*.py[cod]` — Ignore Python-generated files

- Python creates bytecode files when running programs.
- These files can have extensions such as `.pyc`, `.pyo`, and `.pyd`.
- They are generated automatically, so Git usually does not need to track them.

## 4. `.env` — Ignore secret configuration information

- A `.env` file can contain secret information, such as API keys, passwords, and database credentials.
- Adding `.env` to `.gitignore` helps prevent these secrets from being uploaded to GitHub.
- Important: If Git is already tracking the `.env` file, adding it to `.gitignore` alone will not stop tracking it.

step 4:4️⃣
**Step 4: Checking Git**

**Command:** `git --version` 4️⃣

**Purpose:** Checks whether Git is installed and displays its version.

**Importance:** Git helps track code changes and maintain project history.
 Configure Git
1. Set Git Username
git config --global user.name "SRI HARSHA" 4️⃣
Purpose: Tells Git my name so it can record who made the changes.

2. Set Git Email
git config --global user.email "sriharsha.ch2006@gmail.com" 4️⃣
Purpose: Tells Git which email to record with my saved changes.

3. Verify Git Configuration
git config --global --list 4️⃣
Purpose: Checks whether my Git username and email are saved correctly.

Step 5: Initializing Git Repository 5️⃣

Command:
-->git init 5️⃣
Purpose: Creates a Git repository inside the DeepTrace folder to track project changes.

Result: Git successfully initialized the repository at C:/DeepTrace/.git/.

Verification: Ran -->git status 5️⃣
and confirmed that Git is working correctly. The files main.py, .gitignore, and PROJECT_NOTES.md are currently untracked.

Note: The .git folder is hidden by default in Windows. Use 
-->Get-ChildItem -Force 5️⃣
in the VS Code terminal to view it. shows output ./git

**Step 6: Adding Files to Git**

**Command:** `git add .gitignore PROJECT_NOTES.md main.py` 6️⃣
**Purpose:** Adds the selected project files to Git's staging area so they can be saved in a commit.
**Verification:** Used `git status` to confirm the files are staged. 6️⃣

**Step 7: Creating the First Git Commit**7️⃣

**Command:** `git commit -m "Initial project setup"` 7️⃣

**Purpose:** Saves the staged project files as the first checkpoint in Git history.

**Verification:** Used `git log -1 --oneline` to check the commit.7️⃣
Verification: Ran ' git show --stat 12e6d68 '7️⃣
to view the first commit and its files.

Result: Successfully viewed the saved checkpoint, including .gitignore, PROJECT_NOTES.md, and main.py.

**Step 8: Creating the Backend Folder Structure**8️⃣

**Purpose:** Organizes the backend code into separate folders for API endpoints and research services.

**Folders created:** `backend/app/api/` and `backend/app/services/`
this means in backend create new folder app.in app only create 2 folders api,services.
********
API Full Form: Application Programming Interface
Why do we need these folders?
- backend/ — Holds the server-side Python code.
- app/ — Organizes the backend application.
- api/ — Holds the endpoints that the frontend will communicate with.
- services/ — Holds the logic for searching, analysing, and processing research sources.
- frontend/ — Will contain our React interface, using JavaScript and ordinary CSS.

**Step 9: Installing FastAPI and Uvicorn** 9️⃣

**Command:** `python -m pip install fastapi "uvicorn[standard]"`9️⃣

**Purpose:** Installs FastAPI to build the DeepTrace backend API and Uvicorn to run the application locally.
FastAPI — Creates API endpoints that allow other parts of DeepTrace to communicate with the backend.

Uvicorn — Runs our FastAPI application as a local web server.

python -m pip install — Installs these packages into the active Python environment

**Step 8: Installing FastAPI and Uvicorn**

**Command:** `python -m pip install fastapi "uvicorn[standard]"`

**Purpose:** Installs FastAPI to develop the backend API and Uvicorn to run the application.

**Verification:** `python -m pip show fastapi uvicorn`

**Step 9: Creating the First FastAPI Application**

**File:** `main.py`

**Purpose:** Creates the initial DeepTrace backend application using FastAPI.

**Function:** Returns a welcome message when someone visits the home endpoint.

**Status:** Pending testing.
**Step 10: Running the FastAPI Backend**

**Command:** `python -m uvicorn main:app --reload`

**Purpose:** Starts the DeepTrace backend server locally.

**Result:** Uvicorn started successfully on `http://127.0.0.1:8000`.

**Verification:** Application startup completed successfully.

**Status:** Server started successfully; browser testing pending.
**Step 11: Testing the DeepTrace API**

**Purpose:** Checks whether the backend responds correctly to browser requests.

**Tests:**
- Home endpoint (`/`)
- API documentation (`/docs`)
- GET request execution

**Expected result:** Successful response with the DeepTrace welcome message.

**Status:** Pending verification.

**Step 12: Creating a Health Check API**

**File:** `main.py`

**Endpoint:** `/health`

**Purpose:** Checks whether the DeepTrace backend is running properly.

**Expected result:** Returns a healthy status message.

**Status:** Pending verification.**Step 12: Creating a Health Check API**

**File:** `main.py`

**Endpoint:** `/health`

**Purpose:** Checks whether the DeepTrace backend is running properly.

**Result:** Successfully returned the healthy status message.

**Status:** Completed successfully.
**Step 13: Creating a Project Information API**

**File:** `main.py`

**Endpoint:** `/info`

**Purpose:** Displays basic information about the DeepTrace project.

**Verification:** Opened `/info` in the browser and checked the returned project information.

**Status:** Pending verification.

//// some changes 
**Step 14: Organizing the FastAPI Backend**

**Purpose:** Separates API routes from the main application file.

**Files created:** `routes.py` and `__init__.py` files.

**Technologies:** Python and FastAPI.

**Result:** Organized backend with home, health and information endpoints.

**Status:** Pending verification.
next python -m pip install ddgs

Step 17: Installed ddgs 9.16.1.
Step 18: Created web search service and GET /search API.
Status: Testing web search.

Step 19: Created research_service.py.
Connected POST /research to web search.
Status: Testing research workflow.

Step 20: Started webpage extraction module.
Installed trafilatura.
Created extraction_service.py.
Purpose: Extract readable text from research URLs.

Step 21: Connected webpage extraction to research service.
Search results are now passed to Trafilatura.
Extracted webpage content is limited to 10,000 characters per source.
Status: Testing webpage extraction.

Step 21: Webpage extraction tested successfully.
Wikipedia: Success.
GeeksforGeeks: Success.
Simplilearn: Extraction failed.
Step 22: Added extraction statistics and content length.

Step 27: Created analysis_service.py.
Step 28: Prepared source-based LLM analysis.
Step 29: Connected research workflow.
Gemini calls are disabled during development.
Status: Ready for later AI integration.
Step 30: Created deduplication_service.py.
Step 31: Integrated duplicate URL removal into research workflow.
Gemini API calls remain disabled.