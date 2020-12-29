from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import TemplateView, ListView
from django.urls import reverse_lazy

from blog.models import Article


def loginPage(request):
    if request.user.is_authenticated:
        return redirect('home')
    else:
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.info(request, 'Username OR password is incorrect')
        context = {}
        return render(request, 'user/login.html', context)


@login_required(login_url='login')
def home(request):
    query = Article.objects.all()
    context = {'articles': query}
    return render(request, 'user/dashboard.html', context)


class ArticleList(ListView):
    model = Article


class ArticleCreate(CreateView):
    model = Article
    fields = ['name', 'pages']
    success_url = reverse_lazy('books_cbv:book_list')
