from django.apps import AppConfig


class ReviewsConfig(AppConfig):
    name = "reviews"
    verbose_name = "Reseñas"
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"
