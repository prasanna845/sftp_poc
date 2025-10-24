from django.shortcuts import render, redirect
from .forms import DocumentForm

def upload_file(request):
    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()  # uploads via SFTP
            return redirect("success")
    else:
        form = DocumentForm()
    return render(request, "upload.html", {"form": form})

def success(request):
    return render(request, "success.html")
