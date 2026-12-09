"""
Settings del microservicio de Reseñas (API dummy).

Los valores que cambian entre entornos se leen de variables de entorno (o de un
fichero .env en la raíz del micro, ver .env.example).
"""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def env_bool(name, default=False):
    return os.getenv(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


SERVICE_NAME = "reviews"
SERVICE_TITLE = "Reseñas"

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-insecure-reviews-secret-key-change-me")
DEBUG = env_bool("DJANGO_DEBUG", True)
ALLOWED_HOSTS = os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")

# Rutas /dev/* (simular eventos entrantes). Solo para la API dummy.
ENABLE_DEV_ENDPOINTS = env_bool("ENABLE_DEV_ENDPOINTS", True)


# Aplicaciones

INSTALLED_APPS = [
    "config.apps.MongoAdminConfig",
    "config.apps.MongoAuthConfig",
    "config.apps.MongoContentTypesConfig",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django_mongodb_backend",
    "rest_framework",
    "drf_spectacular",
    "common",
    "reviews",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# Base de datos: MongoDB con django-mongodb-backend

DATABASES = {
    "default": {
        "ENGINE": "django_mongodb_backend",
        "HOST": os.getenv("MONGODB_URI", "mongodb://localhost:27017/"),
        "NAME": os.getenv("MONGODB_DB_NAME", "reviews_db"),
        "OPTIONS": {
            # Para que /ready responda rápido si Mongo no está.
            "serverSelectionTimeoutMS": int(os.getenv("MONGODB_TIMEOUT_MS", "2000")),
        },
    },
}
DATABASE_ROUTERS = ["django_mongodb_backend.routers.MongoRouter"]
DEFAULT_AUTO_FIELD = "django_mongodb_backend.fields.ObjectIdAutoField"

MIGRATION_MODULES = {
    "admin": "mongo_migrations.admin",
    "auth": "mongo_migrations.auth",
    "contenttypes": "mongo_migrations.contenttypes",
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# Internacionalización

LANGUAGE_CODE = "es-es"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"


# Django REST Framework

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["common.authentication.DummyTokenAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["common.permissions.IsAuthenticatedDummy"],
    "DEFAULT_RENDERER_CLASSES": [
        "djangorestframework_camel_case.render.CamelCaseJSONRenderer",
        "djangorestframework_camel_case.render.CamelCaseBrowsableAPIRenderer",
    ],
    "DEFAULT_PARSER_CLASSES": [
        "djangorestframework_camel_case.parser.CamelCaseJSONParser",
    ],
    "JSON_UNDERSCOREIZE": {"no_underscore_before_number": True},
    "DEFAULT_PAGINATION_CLASS": "common.pagination.DefaultLimitOffsetPagination",
    "PAGE_SIZE": 20,
    "EXCEPTION_HANDLER": "common.exceptions.api_exception_handler",
    "DEFAULT_SCHEMA_CLASS": "common.schema.AutoSchema",
    # ?format=csv es un parámetro de negocio (review-exports), no negociación de DRF.
    "URL_FORMAT_OVERRIDE": None,
    "DATETIME_FORMAT": "%Y-%m-%dT%H:%M:%SZ",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "API de Reseñas (dummy)",
    "DESCRIPTION": (
        "Microservicio de Reseñas (G4). Autenticación dummy con "
        "`Authorization: Bearer dummy-<userId>`, plan con `X-Plan` "
        "(BASIC, MEDIUM, ADVANCED) y admin con `X-Role: admin`."
    ),
    "VERSION": "0.1.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "SCHEMA_PATH_PREFIX": r"/api/v1",
    "POSTPROCESSING_HOOKS": [
        "drf_spectacular.hooks.postprocess_schema_enums",
        "drf_spectacular.contrib.djangorestframework_camel_case.camelize_serializer_fields",
    ],
}


# Planes (dummy de SPACE). Se elige con la cabecera X-Plan; si falta, DEFAULT_PLAN.
# Pendiente de cerrar con la tabla común de pricing (PREQ-001..004).

PLAN_ORDER = ["BASIC", "MEDIUM", "ADVANCED"]
DEFAULT_PLAN = "BASIC"
PLAN_LIMITS = {
    "BASIC": {
        "maxReviewsPerMonth": 5,
        "externalRatings": False,
        "reviewsExport": False,
    },
    "MEDIUM": {
        "maxReviewsPerMonth": 30,
        "externalRatings": True,
        "reviewsExport": False,
    },
    "ADVANCED": {
        "maxReviewsPerMonth": 100,
        "externalRatings": True,
        "reviewsExport": True,
    },
}

# Reglas de negocio configurables
REPORT_HIDE_THRESHOLD = 3  # FREQ-010: reportes para ocultar una reseña (por confirmar)
EXTERNAL_RATING_CACHE_HOURS = 24  # FREQ-008


# Logging: los eventos "publicados" (Pub/Sub simulado) salen por consola.

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"simple": {"format": "[{levelname}] {name}: {message}", "style": "{"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "simple"}},
    "loggers": {
        "events": {"handlers": ["console"], "level": "INFO", "propagate": False},
        "mocks": {"handlers": ["console"], "level": "INFO", "propagate": False},
    },
}
