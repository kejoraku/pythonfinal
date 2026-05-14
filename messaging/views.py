from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Message
from .forms import MessageForm

@login_required
def message_list(request):
    messages = Message.objects.filter(receiver=request.user).order_by('-date')
    return render(request, 'messaging/message_list.html', {'messages': messages})

@login_required
def message_create(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            return redirect('message_list')
    else:
        form = MessageForm()
    return render(request, 'messaging/message_create.html', {'form': form})

@login_required
def message_detail(request, pk):
    message = get_object_or_404(Message, pk=pk, receiver=request.user)
    if not message.read:
        message.read = True
        message.save()
    return render(request, 'messaging/message_detail.html', {'message': message})
