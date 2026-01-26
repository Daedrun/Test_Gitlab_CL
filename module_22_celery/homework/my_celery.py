"""
В этом файле будут Celery-задачи
"""
import random
import time

from celery import Celery
from celery.schedules import crontab
from mail import send_email, subscribe_email
from image import blur_image
import os

from storage import subscribers
# Конфигурация Celery
celery = Celery(
   'image_blure',
   broker='redis://localhost:6379/0',
   backend='redis://localhost:6379/0',
)

# Задача Celery для обработки изображения
@celery.task
def celery_blur_image(order_id, image_path, email):
    filename = os.path.basename(image_path)
    output_name = os.path.join(
        os.path.dirname(image_path),
        f"blur_{filename}"
    )

    blur_image(image_path, output_name)
    time.sleep(50)

    send_email(order_id, email, output_name)

@celery.task
def send_weekly_email(email):
   subscribe_email(email)


@celery.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):

   # каждую неделю по понедельникам в 6:00 c с добрым утром
   sender.add_periodic_task(
      crontab(hour=6, minute=0, day_of_week=1),
      send_emails_to_all.s()
   )

@celery.task
def send_emails_to_all():
   for email in subscribers:
      send_weekly_email.delay(email)