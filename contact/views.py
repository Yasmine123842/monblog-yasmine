from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactForm


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            try:
                send_mail(
                    subject=f"[Contact] {contact_message.subject}",
                    message=f"De : {contact_message.name} <{contact_message.email}>\n\n{contact_message.message}",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_RECIPIENT],
                )
            except Exception:
                pass
            messages.success(request, "Votre message a bien été envoyé à l'administration.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "contact/contact.html", {"form": form})