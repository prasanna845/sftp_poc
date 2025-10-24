# files/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from .forms import DocumentForm, SignupForm
from .utils import get_user_sftp_storage

def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password1"]
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect("upload")
    else:
        form = SignupForm()
    return render(request, "signup.html", {"form": form})

def upload_file(request):
    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            storage = get_user_sftp_storage(request.user)
            file = form.cleaned_data['file']
            storage.save(file.name, file)
            return redirect("success")
    else:
        form = DocumentForm()
    return render(request, "upload.html", {"form": form})

def success(request):
    return render(request, "success.html")
