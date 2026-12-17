from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
def task_board(request): return render(request, 'tasks/task_board.html', {'tasks': Task.objects.all().order_by('-id')})
def create_task_web(request): Task.objects.create(title=request.POST.get('title'), description=request.POST.get('description', '')) if request.method == 'POST' and request.POST.get('title') else None; return redirect('task_board')
def delete_task(request, task_id): task = get_object_or_404(Task, id=task_id); task.delete(); return redirect('task_board')
def toggle_task(request, task_id): task = get_object_or_404(Task, id=task_id); task.completed = not task.completed; task.save(); return redirect('task_board')
def update_task(request, task_id): task = get_object_or_404(Task, id=task_id); task.title = request.POST.get('title', task.title); task.description = request.POST.get('description', task.description); task.save() if request.method == 'POST' else None; return redirect('task_board')
def meesho_page(request): return render(request, 'tasks/meesho.html')
def diary_page(request): return render(request, 'tasks/diary.html')