from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# 1️⃣ List all tasks
def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')  # newest first
    return render(request, 'todo_app/index.html', {'tasks': tasks})

# 2️⃣ Add a new task
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        if title:  # basic validation
            Task.objects.create(title=title, description=description)
        return redirect('task_list')
    return render(request, 'todo_app/add_task.html')

# 3️⃣ Edit existing task
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    # Prevent editing completed tasks
    if task.is_completed:
        return redirect('task_list')
    
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.save()
        return redirect('task_list')
    
    return render(request, 'todo_app/edit_task.html', {'task': task})


# 4️⃣ Delete task
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task_list')

# 5️⃣ Mark task as completed
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = True
    task.save()
    return redirect('task_list')
