from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import UserMessage

@login_required
def send_message(request):
    if request.method == 'POST':
        text = request.POST.get('message')
        if text:
            UserMessage.objects.create(user=request.user, message=text)
            return redirect('send_message')  # обновляем страницу после отправки
    return render(request, 'messagesystem/send_message.html')
