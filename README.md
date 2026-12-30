# PDFHelp AI — Sunil Pokhrel (Step 1)

## What is included
- Professional dark dashboard
- Sunil Pokhrel initials avatar (SP)
- Sidebar navigation
- PDF selection interface
- Documents page
- Chat interface placeholder
- About page

This step is the UI foundation only. It does not yet extract PDF text or answer questions using Gemini.

## Windows / VS Code setup

1. Extract this ZIP file.
2. In VS Code, open the extracted folder `PDFHelp_AI_Sunil_Personal_Edition`.
3. Open Terminal > New Terminal (PowerShell).
4. Run:

```powershell
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

5. Open http://localhost:8501 if it does not open automatically.

## Important
Run commands from the folder containing `app.py` and `requirements.txt`.
Check the folder with `dir`. Both files must appear in the listing.

No Gemini API key is required in Step 1. Never share your API key in screenshots or chat.
