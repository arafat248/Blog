from django.shortcuts import render
from .models import blog

# Create your views here.
def blog_home(request):
    posts = blog.objects.all().order_by("-created_at")
    return render(request, 'home.html', {'posts':posts})