from django.conf import settings
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views import View

from .forms import LoginForm

User = get_user_model()


class LoginView(View):
    template_name = 'accounts/login.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect(settings.LOGIN_REDIRECT_URL)
        return render(request, self.template_name, {'form': LoginForm()})

    def post(self, request):
        form = LoginForm(request.POST)
        if not form.is_valid():
            return render(request, self.template_name, {'form': form})

        email = form.cleaned_data['email']
        password = form.cleaned_data['password']

        try:
            db_user = User.objects.get(email=email)
            if db_user.is_locked_out():
                return render(request, self.template_name, {
                    'form': form,
                    'lockout': True,
                })
        except User.DoesNotExist:
            db_user = None

        user = authenticate(request, email=email, password=password)
        if user is not None:
            user.reset_failed_attempts()
            login(request, user)
            next_url = request.GET.get('next', settings.LOGIN_REDIRECT_URL)
            return redirect(next_url)

        if db_user is not None:
            db_user.record_failed_attempt()
            if db_user.is_locked_out():
                return render(request, self.template_name, {
                    'form': form,
                    'lockout': True,
                })

        return render(request, self.template_name, {
            'form': form,
            'error': True,
        })


class LogoutView(View):
    def post(self, request):
        logout(request)
        return redirect(settings.LOGIN_URL)


class DashboardView(LoginRequiredMixin, View):
    template_name = 'accounts/dashboard.html'

    def get(self, request):
        return render(request, self.template_name, {'user': request.user})
