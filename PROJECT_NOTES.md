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









