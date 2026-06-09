from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import (
    authenticate,
    login,
    logout
)
from django.contrib.auth.decorators import login_required


def login_view(request):
    """Menangani proses login pengguna."""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("daftar_mahasiswa")

        messages.error(request, "Username atau password salah!")

    return render(request, "accounts/login.html")


@login_required(login_url="/accounts/login/")
def logout_view(request):
    """Menangani proses logout pengguna."""

    logout(request)
    return redirect("login")