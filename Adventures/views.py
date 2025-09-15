from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Post
from .forms import BlogPost
# Create your views here.


def Blog(request):
    p=Post.objects.all()
    return render(request,'index.html',{'posts':p})


def show(request,id):
    show=Post.objects.get(id=id)
    return render(request,'show.html',{'s':show})


def create(request):
    if request.method=="POST":
        form=BlogPost(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect ('/')
    else:
        form=BlogPost()
    return render(request,'create.html',{'create':form})


# def update(request,id):
#     add=Post.objects.get(id=id)
#     form=BlogPost(request.POST,instance=add)

#     if form.is_valid():

#         form.save()
        
#         return redirect ('/')
#     return render(request,'update.html',{'update':add})



def update(request, id):
    post = Post.objects.get(id=id)  # Fetch the post object by ID
    if request.method == "POST":
        form = BlogPost(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = BlogPost(instance=post)  # Pre-fill the form with the post data

    return render(request, 'update.html', {'update': form})



def delete(request,id):
    post=Post.objects.get(id=id)
    post.delete()
    return redirect('/')



