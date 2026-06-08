from django.core.mail import send_mail
from django.conf import settings


def send_invitation_email(user):

    invite_link = f"{settings.FRONTEND_URL}/accept-invite/{user.invite_token}/"

    subject = "You are Invited to Join Our Platform"
    message = f"Hello {user.email},\n\n You have Been Invited to Join Our Platform. Please Click the Link Below to Accept the Invitation\n\n{invite_link}\n\n Thank You!"
    
    send_mail(

        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        fail_silently = False,

    )
    