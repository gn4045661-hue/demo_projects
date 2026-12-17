from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def task_board(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'tasks/task_board.html', {'tasks': tasks})

def create_task_web(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        if title:
            Task.objects.create(title=title, description=description)
    return redirect('task_board')

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task_board')

def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('task_board')

def update_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        if title:
            task.title = title
            task.description = description
            task.save()
    return redirect('task_board')