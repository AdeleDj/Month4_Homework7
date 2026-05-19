from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from . import models, forms

from django.views import generic
from django.urls import reverse
from django.http import HttpResponseRedirect



class RegisterView(generic.CreateView):
    template_name = 'users/register.html'
    form_class = forms.CustomRegisterForm

    def form_valid(self, form):
        form.save()
        return HttpResponseRedirect(reverse('login'))



# #register
# def register_view(request):
#     if request.method == "POST":
#         form = forms.CustomRegisterForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('/login/')
#     else:
#         form = forms.CustomRegisterForm()
#     return render(request, 'users/register.html', {'form': form})


class LoginView(generic.FormView):
    template_name = 'users/login.html'
    form_class = AuthenticationForm

    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)
        return HttpResponseRedirect(reverse('user_list'))

    def get_success_url(self):
        return reverse('user_list')


# #login
# def auth_login_view(request):
#     if request.method == "POST":
#         form = AuthenticationForm(data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             login(request, user)
#             return redirect('/user_list/')
#     else:
#         form = AuthenticationForm()
#     return render(request, 'users/login.html', {'form': form})
    

class LogoutView(generic.View):
    def get(self, request):
        logout(request)
        return HttpResponseRedirect(reverse('login'))


# #logout
# def auth_logout_view(request):
#     logout(request)
#     return redirect('/login/')


class UserListView(generic.ListView):
    template_name = 'users/user_list.html'
    context_object_name = 'us'
    model = models.CustomUser

    def get_queryset(self):
        return self.model.objects.all()


# #user_list
# def user_list_view(request):
#     if request.method == "GET":
#         user_list = models.CustomUser.objects.all()
#     return render(request, 'users/user_list.html', {'us': user_list})