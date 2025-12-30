from django.apps import AppConfig


class AuthenticationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'authentication'

def ready(self):
    #Necessary registration of signals when Django starts up
    import authentication.signals