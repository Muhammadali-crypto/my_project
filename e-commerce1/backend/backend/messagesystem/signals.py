from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings

User = get_user_model()

@receiver(post_save, sender=User)
def notify_admin_on_user_creation(sender, instance, created, **kwargs):
    if created:
        subject = 'Создан новый пользователь'
        message = f'Имя: {instance.username}\nEmail: {instance.email}'
        recipient = settings.ADMIN_EMAIL

        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [recipient])
        print('✅ Письмо отправлено на', recipient)
