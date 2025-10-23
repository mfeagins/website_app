# Flask Website (Converted)

## Run locally
1. Create & activate a virtual environment
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```

2. Install Flask
   ```bash
   pip install Flask
   ```

3. Start the app
   ```bash
   python app.py
   ```

4. Open http://127.0.0.1:5000 in your browser.

## Notes
- HTML files are under `templates/`.
- Static assets were moved to `static/` (css, images, js) and references in HTML were updated to use `{{ url_for('static', filename='...') }}`.
- Internal page links like `about.html` are routed to `/about`.
- Before submission, **delete your `.venv`** folder if you created one locally.