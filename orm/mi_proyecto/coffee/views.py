from django.shortcuts import render, redirect
from .forms import CoffeeRecordForm

def coffee_create(request):
    if request.method == "POST":
        form = CoffeeRecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("coffee_success")
    else:
        form = CoffeeRecordForm()
    return render(request, "coffee_form.html", {"form": form})

def coffee_success(request):
    return render(request, "success.html")
