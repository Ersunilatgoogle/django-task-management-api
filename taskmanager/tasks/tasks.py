from celery import shared_task
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_task_created_notification(user_id, task_title):
    logger.info(f"Task created successfully for user {user_id}: {task_title}")
    print(f"Task created successfully for user {user_id}: {task_title}")
    return f"Notification sent for task: {task_title}"

@shared_task
def send_task_completed_notification(user_id, task_title):
    logger.info(f"Task completed notification sent for user {user_id}: {task_title}")
    print(f"Task completed notification sent for user {user_id}: {task_title}")
    return f"Completion notification sent for task: {task_title}"