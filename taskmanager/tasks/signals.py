from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Task
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=Task)
def task_completed_signal(sender, instance, created, **kwargs):
    if not created and instance.status == 'completed':
        logger.info(f"User {instance.user.username} completed a task: {instance.title}")
        print(f"User {instance.user.username} completed a task: {instance.title}")