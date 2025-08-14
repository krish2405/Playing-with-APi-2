from celery import shared_task

from django.core.mail import send_mail

@shared_task
def send_welcome_emai(user_email):
    print(f"Sending welcome email to {user_email}")

    return f"Welcome email sent to {user_email}"
