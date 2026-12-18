# MonBlog

## Installation
    python -m venv venv
    venv\Scripts\activate
    python -m pip install -r requirements.txt

## Base de données
Avec PostgreSQL (Docker) :
    docker run --name my_postgres_container -e POSTGRES_USER=glsiuser -e POSTGRES_PASSWORD=1234 -e POSTGRES_DB=mydb_docker -p 5434:5432 -d postgres

Ou avec SQLite : `set USE_SQLITE=1`

## Lancement
    python manage.py makemigrations
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Site : http://127.0.0.1:8000/ · Administration : /admin/

## E-mails
Par défaut, les messages du formulaire de contact s'affichent dans le terminal. Pour un envoi réel, définissez `EMAIL_BACKEND`, `EMAIL_HOST_PASSWORD` et `CONTACT_RECIPIENT`.
