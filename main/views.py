from django.shortcuts import render
from .models import Author, Post
from django.contrib.auth.decorators import login_required


@login_required
def list_view(request):
    posts=Post.objects.all()
    return render(request, 'list.html', {'posts': posts})
