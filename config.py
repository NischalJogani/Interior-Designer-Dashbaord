"""
Configuration file for the Interior Design Project Management System
Contains database credentials and application settings
"""

import os
import streamlit as st

# =====================================================
# DATABASE CONFIGURATION
# =====================================================
# Priority: Railway env vars > Streamlit secrets > Local defaults
# Railway automatically sets MYSQLHOST, MYSQLUSER, MYSQLPASSWORD, MYSQLDATABASE, MYSQLPORT

DB_CONFIG = None
DB_CONFIG_SOURCE = None
SECRETS_ERROR = None

def _with_ssl_defaults(db_config):
    config_with_ssl = dict(db_config)
    config_with_ssl.setdefault('ssl_disabled', False)
    config_with_ssl.setdefault('ssl_verify_cert', False)
    config_with_ssl.setdefault('ssl_verify_identity', False)
    return config_with_ssl

try:
    db_secrets = st.secrets.get("database")
    if db_secrets:
        DB_CONFIG = _with_ssl_defaults({
            'host': db_secrets["host"],
            'user': db_secrets["user"],
            'password': db_secrets["password"],
            'database': db_secrets["database"],
            'port': int(db_secrets.get("port", 3306))
        })
        DB_CONFIG_SOURCE = "streamlit_secrets"
        print("✓ Using Streamlit secrets configuration (with SSL)")
except Exception as e:
    SECRETS_ERROR = str(e)

if DB_CONFIG is None and os.getenv('MYSQLHOST'):
    # Railway deployment
    DB_CONFIG = _with_ssl_defaults({
        'host': os.getenv('MYSQLHOST'),
        'user': os.getenv('MYSQLUSER'),
        'password': os.getenv('MYSQLPASSWORD'),
        'database': os.getenv('MYSQLDATABASE'),
        'port': int(os.getenv('MYSQLPORT', 3306))
    })
    DB_CONFIG_SOURCE = "railway_env"
    print("✓ Using Railway MySQL environment variables (with SSL)")

if DB_CONFIG is None:
    # Final fallback to generic environment variables or defaults
    if SECRETS_ERROR:
        print(f"Warning: Could not load Streamlit secrets. Error: {SECRETS_ERROR}")
    DB_CONFIG = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'database': os.getenv('DB_NAME', 'interior_designer_app_prisha_csia'),
        'port': int(os.getenv('DB_PORT', 3306))
    }
    DB_CONFIG_SOURCE = "fallback_env"

# =====================================================
# FILE STORAGE PATHS
# =====================================================
# Base directory for all uploads
BASE_UPLOAD_DIR = os.path.join(os.path.dirname(__file__), 'uploads')

# Subdirectories for organized storage
REFERENCE_LIBRARY_DIR = os.path.join(BASE_UPLOAD_DIR, 'projects', '{project_id}', 'reference')
DRAWINGS_DIR = os.path.join(BASE_UPLOAD_DIR, 'projects', '{project_id}', 'drawings')
GALLERY_DIR = os.path.join(BASE_UPLOAD_DIR, 'projects', '{project_id}', 'gallery')
WHITEBOARD_DIR = os.path.join(BASE_UPLOAD_DIR, 'projects', '{project_id}', 'whiteboard')

# =====================================================
# SESSION & COOKIE SETTINGS
# =====================================================
# Try to load from Streamlit secrets first, fallback to defaults
try:
    COOKIE_NAME = st.secrets["session"]["cookie_name"]
    COOKIE_KEY = st.secrets["session"]["cookie_key"]
    COOKIE_EXPIRY_DAYS = st.secrets["session"]["cookie_expiry_days"]
except Exception:
    # Fallback to environment variables or defaults
    COOKIE_NAME = os.getenv('COOKIE_NAME', 'interior_design_session')
    COOKIE_KEY = os.getenv('COOKIE_KEY', 'interior_design_secret_key_change_in_production')
    COOKIE_EXPIRY_DAYS = int(os.getenv('COOKIE_EXPIRY_DAYS', 30))

# =====================================================
# APPLICATION SETTINGS
# =====================================================
APP_TITLE = "Interior Design Project Management System"
PAGE_ICON = "🏠"

# Default task list for new projects
DEFAULT_TASKS = [
    "Site Survey & Measurements",
    "Conceptual Design",
    "3D Modeling & Visualization",
    "Material Selection",
    "Electrical Layout Planning",
    "Plumbing Layout Planning",
    "Furniture Procurement",
    "Painting & Wall Finishing",
    "Flooring Installation",
    "Lighting Installation",
    "Furniture Installation",
    "Final Styling & Accessories",
    "Quality Check & Handover"
]

# Default budget categories
DEFAULT_BUDGET_CATEGORIES = [
    "Design Fees",
    "Furniture",
    "Lighting Fixtures",
    "Wall Paint & Finishes",
    "Flooring Materials",
    "Kitchen & Bathroom Fittings",
    "Curtains & Blinds",
    "Electrical Work",
    "Plumbing Work",
    "Carpentry",
    "Decorative Accessories",
    "Contingency Fund"
]

# =====================================================
# HELPER FUNCTION TO CREATE UPLOAD DIRECTORIES
# =====================================================
def create_upload_directories():
    """
    Create necessary upload directories if they don't exist
    """
    os.makedirs(BASE_UPLOAD_DIR, exist_ok=True)
    print(f"Upload directories initialized at: {BASE_UPLOAD_DIR}")

# =====================================================
# ALLOWED FILE EXTENSIONS
# =====================================================
ALLOWED_IMAGE_EXTENSIONS = ['png', 'jpg', 'jpeg', 'gif', 'webp']
ALLOWED_DRAWING_EXTENSIONS = ['pdf', 'dwg', 'dxf', 'png', 'jpg', 'jpeg']
