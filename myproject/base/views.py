from django.shortcuts import render,redirect
from .models import *

# Create your views here.
def home(request):
    a=Taskmodel.objects.filter(is_delete=0)
    return render(request, 'home.html', {'task':a})

def add(request):
    if request.method=="POST":
        Taskmodel.objects.create(
            title=request.POST['title'],
            description=request.POST['description']
        )
        return redirect('home')
    return render(request, 'add.html')

def complete(request):
    a=CompleteModel.objects.all()
    return render(request, 'complete.html', {'task':a})

def trash(request):
    a=Taskmodel.objects.filter(is_delete=1)
    return render(request, 'trash.html',{'task':a})

def about(request):
    return render(request, 'about.html')    

def update(request, pk):
    a=Taskmodel.objects.get(id=pk)
    if request.method=="POST":
        a.title=request.POST['title']
        a.description=request.POST['description']
        a.save()
        return redirect('home')
    return render(request, 'add.html', {'task':a})

def delete_(request, pk):
    a=Taskmodel.objects.get(id=pk)
    a.is_delete=True
    a.save()
    return redirect('trash')

def delete_permanent(request, pk):
    a=Taskmodel.objects.get(id=pk)
    a.delete()
    return redirect('trash')

def restore(request, pk):
    a=Taskmodel.objects.get(id=pk)
    a.is_delete=0
    a.save()
    return redirect('home')

def delete_all(request):
    Taskmodel.objects.filter(is_delete=0).update(is_delete=1)
    return redirect('trash')

def completed(request, pk):
    a=Taskmodel.objects.get(id=pk)
    CompleteModel.objects.create(
        title=a.title,
        description=a.description
    )
    a.delete()
    return redirect('complete')

def restore_all(request):
    Taskmodel.objects.filter(is_delete=1).update(is_delete=0)
    return redirect('home')


def delete_all_from_complete(request,pk):
    a=Taskmodel.objects.get(id=pk)
    a.is_delete=True
    a.save()
    return redirect('trash')

def Complete_All(request):
    a=Taskmodel.objects.filter(is_delete=0)
    for i in a:
        CompleteModel.objects.create(
            title=i.title,
            description=i.description
        )
    Taskmodel.objects.filter(is_delete=0).delete()
    return redirect('complete')

def delete_all_completed(request):
    a = CompleteModel.objects.all()
    for i in a:
        Taskmodel.objects.create(
            title=i.title,
            description=i.description,
            is_delete=1
        )
    a.delete()
    return redirect('trash')



