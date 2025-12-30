from django.shortcuts import render, redirect
from .forms import LeaveRequestForm
from .models import LeaveRequest

def leave_request_view(request):
    if request.method == "POST":
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('leave_success')
    else:
        form = LeaveRequestForm()

    return render(request, 'leave/leave_form.html', {'form': form})

def leave_success_view(request):
    return render(request, 'leave/leave_success.html')

def leave_list_view(request):
    requests = LeaveRequest.objects.order_by('-submitted_at')
    return render(request, 'leave/leave_list.html', {'requests': requests})

