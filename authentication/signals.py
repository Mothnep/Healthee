from django.db.models.signals import post_save  # Signal when a model is saved
from django.dispatch import receiver #Receiving decorator to connect function to signal
from django.contrib.auth.models import User
from account.models import Member

"""
    Signals need to be imported in apps.py of the current application
    so that the signals are imported when django starts.
    def ready() is called when django is launched

"""

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        try:
            Member.objects.create(user=instance)
        except:
            print("Failed to create the member")
        else:
            print(f"New Member created: {instance.username}")