from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages




# ---------- HOME / DASHBOARD ----------
@login_required(login_url='loginpage')
def home(request):
    return render(request, 'avalaible_slots.html')




# ---------- REGISTER ----------
def registerationspage(request):
    if request.method == "POST":
        name = request.POST.get("name", "")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('registerationspage')

        if User.objects.filter(username=email).exists():
            messages.error(request, "User already exists")
            return redirect('registerationspage')

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        user.first_name = name  # ✅ safe now
        user.save()

        messages.success(request, "Account created successfully")
        return redirect('loginpage')

    return render(request, 'registerations.html')


# ---------- LOGIN ----------
def loginpage(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)   # ✅ CORRECT
            return redirect('home')
        else:
            messages.error(request, "Invalid email or password")

    return render(request, 'login.html')


# ---------- LOGOUT ----------
def logoutpage(request):
    logout(request)
    return redirect('loginpage')


def reservationpage(request):
    return render(request,'reservations.html')

def paymentpage(request):
    return render(request,'payment.html')



