run:
	python manage.py runserver 0.0.0.0:8000

migrate:
	python manage.py migrate

migrations:
	python manage.py makemigrations

superuser:
	python manage.py createsuperuser

celery:
	celery -A config.celery_app worker -l info

celery-beat:
	celery -A config.celery_app beat -l info

lint:
	python -m compileall .

