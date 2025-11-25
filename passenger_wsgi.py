"""
Passenger WSGI file untuk shared hosting
File ini digunakan oleh Passenger (di cPanel) untuk run Django
"""

import os
import sys

# Add project directory to path
INTERP = os.path.expanduser("~/virtualenv/desa_digital/bin/python")
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

# Setup paths
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'venv/lib/python3.10/site-packages'))

# Load environment variables
from dotenv import load_dotenv
project_folder = os.path.expanduser(os.path.dirname(__file__))
load_dotenv(os.path.join(project_folder, '.env'))

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings_prod')

# Import Django WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
