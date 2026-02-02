export DJANGO_READ_DOT_ENV_FILE=1

help:
	@echo "-----------------HELP-----------------"
	@echo "This project requires poetry for building."
	@echo "make install: installs the project dependencies (no dev)."
	@echo "make run: runs the project."
	@echo "make makemigrations: creates migrations for all apps."
	@echo "make migrate: applies all migrations."
	@echo "--------------------------------------"


install:
	pip install -r requirements.txt

run:
	python manage.py runserver

makemigrations:
	python manage.py makemigrations

migrate:
	python manage.py migrate
