from django.shortcuts import render

# Create your views here.
def myindexview(request):
    return render(request, 'App1/index.html')