# Ex02 Time Table

## Aim

Create a Django webpage that displays a weekly class timetable using an HTML table.

## Project

- Django project: `slot_timetable`
- Django app: `timetable`
- Page template: `templates/timetable/home.html`
- The timetable currently contains sample course names and rooms. Update the schedule in `timetable/views.py` to use your own slots.

## Run locally

Create and activate a virtual environment, install Django, apply migrations, and start the development server.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> to view the timetable. The Django admin is available at <http://127.0.0.1:8000/admin/>.

For deployments, set a persistent `DJANGO_SECRET_KEY` environment variable and configure `DEBUG` and `ALLOWED_HOSTS` for your environment.

## Result

The Django development server renders a responsive weekly timetable with days, class times, course names, rooms, and break periods.
