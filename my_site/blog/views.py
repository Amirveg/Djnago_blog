from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import test
from .forms import first_form
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.utils.datastructures import MultiValueDictKeyError






def home(request):
    if request.GET.get('date'):            
        last = request.GET['date']
        db = test.objects.all().order_by(last)
    elif request.GET.get('users'):    
            new = request.GET['users']
            db = test.objects.all().filter(author=new)
    else:        
        db = test.objects.all()
    paginator = Paginator(db, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    volume = paginator.count
    return render(request, 'blog/base.html',context={'page_obj':page_obj,
                                                     'volume':volume})


    

def check(request, slug_post):
    a = get_object_or_404(test, slug=slug_post)
    return render(request, 'blog/post.html',context={'a':a})



@login_required
def addpost(request):
    if request.method == 'POST':
        form = first_form(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
    else:            
        form = first_form()
    return render(request, 'blog/newpost.html', context={'form':form})


def about(request):
    return render(request, 'blog/about.html')