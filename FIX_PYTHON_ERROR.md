# 🛠️ How to Fix "Python was not found" on Windows

The error you are seeing happens because **Python is installed, but Windows doesn't know where it is.** You must add Python to your "Environment Variables" (PATH).

### ✅ Option 1: The Easiest Fix (Re-install)
If you aren't comfortable with system settings, do this:
1.  Go to **Add or Remove Programs** in Windows and **Uninstall Python**.
2.  Download the installer again from [python.org](https://www.python.org/downloads/).
3.  **CRITICAL:** When the installer starts, check the box at the bottom that says **"Add Python to PATH"**.
4.  Click **Install Now**.
5.  **Restart your computer** (or at least close and reopen the Command Prompt).

---

### ⚙️ Option 2: Manual Fix (No Re-install needed)
If you don't want to uninstall, follow these steps:

1.  **Find where Python is installed:**
    *   Open your Start Menu and type `python`.
    *   Right-click the Python app and select **Open file location**.
    *   If it shows a shortcut, right-click that shortcut and select **Open file location** again.
    *   **Copy the path** in the top bar (it usually looks like `C:\Users\YourName\AppData\Local\Programs\Python\Python311`).

2.  **Add to System PATH:**
    *   Press the **Windows Key** and type **"env"**.
    *   Select **"Edit the system environment variables"**.
    *   Click the **Environment Variables** button at the bottom right.
    *   Under **User variables**, find the one named **Path** and click **Edit**.
    *   Click **New** and paste the path you copied in Step 1.
    *   Click **New** again and paste the same path but add `\Scripts` at the end (e.g., `...\Python311\Scripts`).
    *   Click **OK** on all windows.

3.  **Verification:**
    *   Open a **NEW** Command Prompt.
    *   Type `python --version`. It should now show your version!

---

### 🚀 After Fixing:
Once `python --version` works, simply go to your project folder and:
1.  **Double-click `run.bat`**
2.  The script will now find Python and handle everything else!

---

### ❌ Stop using these commands:
In your screenshot, you were typing `# On Windows:` and `source venv/bin/activate`. 
*   Lines starting with `#` are comments for humans, not commands for the computer.
*   `source` is only for Mac/Linux. On Windows, the `run.bat` handles activation for you automatically.
