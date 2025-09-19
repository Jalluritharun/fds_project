from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
import json

from .models import BlogPost   # Ensure this model exists in models.py

def home(request):
    """Render home page where blog will be shown"""
    return render(request, 'index.html')

def fetch_posts(request):
    """Return all blog posts as JSON for AJAX"""
    posts = BlogPost.objects.all().order_by('-created_at')
    data = [{"id": p.id, "title": p.title, "content": p.content} for p in posts]
    return JsonResponse(data, safe=False)

@csrf_exempt
def add_post(request):
    """Create a new post (no login required)"""
    if request.method == "POST":
        body = json.loads(request.body.decode("utf-8"))
        title = body.get("title")
        content = body.get("content")
        post = BlogPost.objects.create(title=title, content=content)
        return JsonResponse({"id": post.id, "title": post.title, "content": post.content})
    return HttpResponseForbidden()

@csrf_exempt
def edit_post(request, pk):
    """Edit an existing post"""
    post = get_object_or_404(BlogPost, pk=pk)
    if request.method == "POST":
        body = json.loads(request.body.decode("utf-8"))
        post.title = body.get("title")
        post.content = body.get("content")
        post.save()
        return JsonResponse({"id": post.id, "title": post.title, "content": post.content})
    return HttpResponseForbidden()

@csrf_exempt
def delete_post(request, pk):
    """Delete a post"""
    post = get_object_or_404(BlogPost, pk=pk)
    if request.method == "POST":
        post.delete()
        return JsonResponse({"status": "deleted"})
    return HttpResponseForbidden()
