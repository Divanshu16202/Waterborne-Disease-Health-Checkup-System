"""
Django settings for Unit1 project.
"""

from pathlib import Path

# ============================
# Base Directory
# ============================
BASE_DIR = Path(__file__).resolve().parent.parent


# ============================
# Security
# ============================
SECRET_KEY = 'django-insecure-l@%4=ckol6n@q&e5#zr#+utmw^5(2l!t0l55hnnx3&f88)5k6b'
DEBUG = True
ALLOWED_HOSTS = ["*"]


# ============================
# Authentication Redirects
# ============================
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'login'


# ============================
# Installed Apps
# ============================
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # ✅ your main app
    'myapp',
]


# ============================
# 🔴 IMPORTANT: Custom User Model
# ============================
AUTH_USER_MODEL = 'myapp.User'
# 👆 This line is REQUIRED because you have a custom User model


# ============================
# Middleware
# ============================
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ============================
# URLs & WSGI
# ============================
ROOT_URLCONF = 'Unit1.urls'
WSGI_APPLICATION = 'Unit1.wsgi.application'


# ============================
# Templates
# ============================
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# ============================
# Database
# ============================
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ============================
# Password Validation
# ============================
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ============================
# Internationalization
# ============================
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# ============================
# Static & Media Files
# ============================
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'


# ============================
# Default Primary Key
# ============================
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
