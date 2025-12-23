@echo off
echo Starting Pskov Live...
echo.

echo 1. Activating virtual environment...
call venv\Scripts\activate.bat

echo 2. Installing dependencies...
pip install -r requirements.txt

echo 3. Applying migrations...
python manage.py migrate

echo 4. Collecting static files...
python manage.py collectstatic --noinput

echo 5. Starting development server...
echo.
echo Open in browser: http://localhost:8000
echo Press Ctrl+C to stop
echo.

python manage.py runserver