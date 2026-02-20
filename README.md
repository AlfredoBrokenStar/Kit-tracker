# Kit-tracker

A personal collection tracker for model kits — Gunpla, 30 Minute Missions, figure kits, and more.

## Features

- Track kits across build stages: **Backlog**, **In Progress**, **Completed**
- Record kit details: brand, line/series, grade, scale, and notes
- Filter your collection by status, grade, or line
- Dashboard with collection stats and recent additions

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## Tech Stack

- Python / Flask
- SQLite via Flask-SQLAlchemy
- Jinja2 templates
