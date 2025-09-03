from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import LeaveRequest
from .forms import LeaveRequestForm


# Create your views here.


@login_required
def leave_list(request):
    if request.user.is_superuser or request.user.is_staff:
        leaves = LeaveRequest.objects.all()
    else:
        leaves = LeaveRequest.objects.filter(employee=request.user)
    return render(request, 'leave_list.html', {'leaves': leaves})

@login_required
def leave_create(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.employee = request.user
            leave.save()
            messages.success(request, "Leave request submitted successfully.")
            return redirect('leave_list')
    else:
        form = LeaveRequestForm()
    return render(request, 'leave_form.html', {'form': form})

@login_required
def leave_edit(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)

    if request.user != leave.employee and not request.user.is_staff and not request.user.is_superuser:
        return redirect('leave_list')

    if request.method == 'POST':
        form = LeaveRequestForm(request.POST, instance=leave)
        if form.is_valid():
            form.save()
            messages.success(request, "Leave request updated successfully.")
            return redirect('leave_list')
    else:
        form = LeaveRequestForm(instance=leave)
    return render(request, 'leave_form.html', {'form': form})

@login_required
def leave_delete(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)

    if request.user != leave.employee and not request.user.is_superuser:
        messages.error(request, "You do not have permission to delete this request.")
        return redirect('leave_list')
    
    leave.delete()
    messages.success(request, "Leave request deleted successfully.")
    return redirect('leave_list')

@login_required
@user_passes_test(lambda u: u.is_staff or u.is_superuser)
def approve_leave(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    leave.status = 'APPROVED'
    leave.save()
    messages.success(request, f"Leave request for {leave.employee.username} has been approved.")
    return redirect('leave_list')

@login_required
@user_passes_test(lambda u: u.is_staff or u.is_superuser)
def reject_leave(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    leave.status = 'REJECTED'
    leave.save()
    messages.success(request, f"Leave request for {leave.employee.username} has been rejected.")
    return redirect('leave_list')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")
            return redirect('leave_list')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login_view')