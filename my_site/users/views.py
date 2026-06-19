from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout 
from django.contrib.auth.decorators import login_required

from .forms import userform, register_form, profile_user, passwordchangeform
from django.contrib.auth.views import PasswordChangeView, PasswordChangeDoneView
from django.urls import reverse_lazy



def registration(request):
    if request.method == 'POST':
        form = register_form(request.POST)
        if form.is_valid():
            usr = form.save(commit=False)
            usr.set_password(form.cleaned_data['password2'])
            usr.save()
            login(request, usr, backend='django.contrib.auth.backends.ModelBackend')
            return redirect('home')
    else:    
        form = register_form()
    return render(request, 'users/registration.html', context = {'form':form})



def authorization(request):
    if request.method == 'POST':
        print(request.POST['next'])
        form = userform(request.POST)
        if form.is_valid():
            usr = authenticate(request, username = form.cleaned_data['user'], password = form.cleaned_data['password'])
            if usr and usr.is_active and request.POST['next']:
                login(request, usr)
                return redirect(request.POST['next'])
            if usr and usr.is_active:
                login(request, usr)
                return redirect('home')
            else:
                messages.error(request,'неверные данные')
    else:
        form = userform()
    return render(request, 'users/authorization.html', context = {'form':form})


def profile(request, my_id):
    if request.method == 'POST':
        form = profile_user(request.POST, initial={'my_email':request.user.email}, instance=request.user)
        print('qwerty')
        if form.is_valid():
            form.instance.username = form.cleaned_data['username']
            form.save()
            return redirect('home')
    else:    
        form = profile_user(initial={'my_email':request.user.email,
                            'username':request.user.username})
    return render(request, 'users/user.html', context={'form':form})



class PasswordChange(PasswordChangeView):
    form_class = passwordchangeform
    success_url = reverse_lazy('password_change_done')
    template_name = 'users/password_change.html'
    

class PasswordChangeDone(PasswordChangeDoneView):
    template_name = 'users/password_change_done.html'


def logout_user(request):
    logout(request)
    return redirect('home')