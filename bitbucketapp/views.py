from django.http import HttpResponse
from django.shortcuts import render

# # Create your views here.
def index(request):
    return render(request,'index.html')
#Return hello world
# def index(request):
#     return HttpResponse("Hello World")

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Register

def register(request):
    if request.method == "POST":
        name = request.POST.get("name")  
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        phone = request.POST.get("phone")
        profile_pic = request.FILES.get("profile_pic")

        # 1️⃣ Empty field validation
        if not all([name, email, password, confirm_password, phone]):
            messages.error(request, "All fields are required")
            return redirect("register")

        # 2️⃣ Password match validation
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        # 3️⃣ Email already exists validation
        if Register.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect("register")

        # 4️⃣ Phone number length validation
        if len(phone) < 10:
            messages.error(request, "Phone number must be at least 10 digits")
            return redirect("register")

        # 5️⃣ Save data
        user = Register(
            name=name,
            email=email,
            password=password,  # ⚠️ plain text (for learning only)
            phone=phone,
            profile_pic=profile_pic
        )
        user.save()

        messages.success(request, "Registration successful")
        return redirect("register")

    return render(request, "register.html")
