from django.apps import AppConfig


class AplicatieVestimentaraConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'aplicatie_vestimentara'
    def ready(self):
        from . import signals
        return super().ready()