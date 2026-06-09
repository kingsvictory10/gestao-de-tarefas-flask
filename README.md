# Flask App Skeleton

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
flask --app wsgi run --debug
```

Then open `http://127.0.0.1:5000`.

If port `5000` is already in use, run on another port:

```powershell
flask --app wsgi run --debug --port 5001
```

## Project layout

- `wsgi.py`: Flask entrypoint for `flask --app ...`
- `app/`: application package (factory + routes)
- `app/templates/`: Jinja templates
- `app/static/`: static assets (CSS)

