@echo off
REM Local deployment test script untuk Windows
REM Test production settings di local sebelum deploy

echo ================================
echo Desa Digital - Local Production Test
echo ================================
echo.

REM Check if .env exists
if not exist .env (
    echo Error: .env file tidak ditemukan!
    echo Copy .env.example ke .env dan isi dengan konfigurasi
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Test with production settings
echo.
echo Testing dengan production settings...
echo.
python manage.py check --settings=config.settings_prod

echo.
echo ================================
echo Test completed!
echo ================================
echo.
echo Untuk run server dengan production settings:
echo python manage.py runserver --settings=config.settings_prod
echo.
pause
