from django.shortcuts import render,redirect
from .models import Task
# Create your views here.

def index(reqeust):
    tasks = Task.objects.all()

    if reqeust.method=='POST':
        title = reqeust.POST.get('title')
        if title:
            Task.objects.create(title=title)
        return redirect('/')
    
    return render(reqeust,'index.html',{'tasks':tasks})


def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect('/')

def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('/')