# CampusFind
A University Lost and Found Management System. Local classroom demo, not a production deployment.

## Setup (Python 3.10+)
Open a terminal in the folder containing manage.py.

```sh
python -m venv .venv
```
Windows PowerShell: `.venv\Scripts\Activate.ps1` (or use `.venv\Scripts\python.exe` instead of python). Linux/macOS: `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and http://127.0.0.1:8000/admin/.
The database is initialized by migrate; seed_demo adds categories and example posts. Create your own admin credentials. No student login needed. Staff can edit/delete from item details after admin login. Both apps support full CRUD. Category deletion is protected while items reference it.

## Matching
On each detail page, query the opposite table for the same category ID and an exact name or shared name substring. Location/date are displayed, not required for matching. Results are suggestions, not proof of ownership. No background jobs, AI or extra models.

## Files
- lost_items: Category and LostItem, forms, views, URLs, admin, tests.
- found_items: FoundItem, forms, views, URLs, admin.
- templates: shared pages; static: CSS; media: sample image.

## Verification
Run `python manage.py check`, `python manage.py makemigrations --check --dry-run`, and `python manage.py test`. Runtime tests were not executed in the generation environment because Django could not be installed. Python syntax was checked. The included db.sqlite3 is an empty SQLite starter; migrate and seed it before submission.

## Submission checklist
After setup, include populated db.sqlite3, sample media, all source files and requirements.txt in GroupNo_CampusFind.zip. Create the separate report PDF with cover, introduction, ER diagram, database design, project structure, screenshots, contribution table, limitations and references. Each member must make real regular GitHub commits; share the repository link. The assignment says four items but lists three; confirm with instructor. Cite AI assistance in references. Do not publish real contact details or admin credentials. Public posting has no anti-spam or ownership verification; use locally for coursework only.
