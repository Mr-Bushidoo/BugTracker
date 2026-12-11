# Bug Tracker (Django)

A small web app where a team reports software bugs, assigns them to developers and tracks their status.

## Apps and models

| App | Model | Purpose |
|---|---|---|
| accounts | Developer | Team members who can be assigned bugs |
| bugs | Project | A software project that bugs belong to |
| bugs | Bug | A reported bug (main model, full CRUD) |

Foreign keys: `Bug.project → Project`, `Bug.assigned_to → Developer`

## Pages

| Page | URL |
|---|---|
| Home | `/` |
| List | `/bugs/` |
| Detail | `/bugs/<id>/` |
| Form (create) | `/bugs/new/` |
| Form (edit) | `/bugs/<id>/edit/` |
| Delete | `/bugs/<id>/delete/` |
| Admin | `/admin/` |

## How to run (first time)

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt

python manage.py makemigrations accounts bugs
python manage.py migrate
python manage.py loaddata sample_data
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/ and the admin panel at http://127.0.0.1:8000/admin/.
