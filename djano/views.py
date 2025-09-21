from django.shortcuts import render

# Create your views here.
def third(request):
    context ={
        'name':'likon',
        'age':23,
        'gender':'M',
        'loc':'dhaka',
    }
    return render(request, 'django/dan.html', {'name':'likon', 'loc':'dhaka','gender':'M'})