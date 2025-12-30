# from django.shortcuts import render

# # Create your views here.

# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
# from django.contrib import messages

# def registerationspage(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         email = request.POST.get("email")
#         password = request.POST.get("password")
#         confirm_password = request.POST.get("confirm_password")

#         if password != confirm_password:
#             messages.error(request, "Passwords do not match")
#             return redirect('registerationspage')

#         if User.objects.filter(username=email).exists():
#             messages.error(request, "User already exists")
#             return redirect('registerationspage')

#         user = User.objects.create_user(
#             username=email,
#             email=email,
#             password=password,
#             first_name=name
#         )
#         user.save()

#         messages.success(request, "Account created successfully")
#         return redirect('loginpage')

#     return render(request, 'registerations.html')

