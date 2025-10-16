from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.forms import inlineformset_factory
from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth import authenticate, login, logout

from django.contrib import messages

from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.contrib.auth.hashers import make_password

# Create your views here.
from .models import *
from .forms import *

from .decorators import unauthenticated_user, allowed_users, admin_only
# Create your views here.

def custom_404(request, exception):
    return render(request, 'rate/404.html', status=404)


def index(request):
    context = {}
    return render (request, "rate/index.html", context)

def about(request):
    context = {}
    return render (request, "rate/about.html", context)

@login_required (login_url = "login")
def account_funding(request):
    context = {}
    return render (request, "rate/account_funding.html", context)

@login_required (login_url = "login")
def accounts(request):
    context = {}
    return render (request, "rate/accounts.html", context)

@login_required (login_url = "login")
def buy_crypto(request):
    context = {}
    return render (request, "rate/buy_crypto.html", context)


def commodities(request):
    context = {}
    return render (request, "rate/commodities.html", context)

def contact(request):
    context = {}
    return render (request, "rate/contact.html", context)

@login_required (login_url = "login")
def copy_traders(request):
    context = {}
    return render (request, "rate/copy_traders.html", context)

@login_required (login_url = "login")
def copy_trading(request):
    context = {}
    return render (request, "rate/copy_trading.html", context)

@login_required (login_url = "login")
def dashboard(request):
    context = {}
    return render (request, "rate/dashboard.html", context)

def faq(request):
    context = {}
    return render (request, "rate/faq.html", context)

def forgot_password(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username_or_email')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        try:
            # Find user by username or email
            user = User.objects.filter(username=username_or_email).first() or \
                   User.objects.filter(email=username_or_email).first()
            
            if not user:
                messages.error(request, "User not found.")
                return redirect('forgot_password')

            if new_password != confirm_password:
                messages.error(request, "Passwords do not match.")
                return redirect('forgot_password')

            # Save new password
            user.password = make_password(new_password)
            user.save()
            messages.success(request, "Password reset successful! You can now log in.")
            return redirect('login')

        except Exception as e:
            messages.error(request, f"Error: {e}")

    return render(request, 'rate/forgot_password.html')

@login_required (login_url = "login")
def livechat(request):
    context = {}
    return render (request, "rate/livechat.html", context)

def logoutUser(request):
    logout (request)
    return redirect ('login')

def loginPage(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')

        # Try to get user by email if "@" is detected
        user = None
        if '@' in username_or_email:
            try:
                user_obj = User.objects.get(email=username_or_email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None
        else:
            user = authenticate(request, username=username_or_email, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username/email or password.')

    context = {}
    return render(request, 'rate/login.html', context)


def payment_policy(request):
    context = {}
    return render (request, "rate/payment_policy.html", context)


def plans(request):
    context = {}
    return render (request, "rate/plans.html", context)


def privacy_policy(request):
    context = {}
    return render (request, "rate/privacy_policy.html", context)

@unauthenticated_user
def register(request):
    form = CreateUserForm()
    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data.get('password1')
            user.set_password(password)
            user.save()

            # log them in immediately
            user = authenticate(request, username=user.username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Account was created for {user.username}')
                return redirect('dashboard')  # change to your actual dashboard page

    context = {'form': form}
    return render(request, "rate/register.html", context)

@login_required (login_url = "login")
def send_funds(request):
    context = {}
    return render (request, "rate/send_funds.html", context)

@login_required (login_url = "login")
def stocks(request):
    context = {}
    return render (request, "rate/stocks.html", context)

def terms(request):
    context = {}
    return render (request, "rate/terms.html", context)

def privacy_policy(request):
    context = {}
    return render (request, "rate/privacy_policy.html", context)

def trading_assest(request):
    context = {}
    return render (request, "rate/trading_assest.html", context)


@login_required (login_url = "login")
def upgrade(request):
    context = {}
    return render (request, "rate/upgrade.html", context)

@login_required (login_url = "login")
def pin(request):
    context = {}
    return render (request, "rate/pin.html", context)



@login_required (login_url = "login")
def user_profile(request):
    profile = request.user.profile
    form = ProfileForm (instance = profile)

    if request.method == 'POST':
        form = ProfileForm (request.POST, request.FILES, instance = profile)
        if form.is_valid ():
            form.save ()

    context = {'form': form}
    return render (request, "rate/user_profile.html", context)

@login_required (login_url = "login")
def withdraw_my_funds(request):
    user = request.user

    withdraw = Withdraw.objects.filter(user=user)

    context = {'withdraw':withdraw}
    return render (request, "rate/withdraw_my_funds.html", context)    

@login_required (login_url = "login")
def withdraw_trade_bonus(request):
    user = request.user

    withdraw = Withdraw.objects.filter(user=user)

    context = {'withdraw':withdraw}
    return render (request, "rate/withdraw_trade_bonus.html", context)

@login_required (login_url = "login")
def withdrawal_history(request):
    user = request.user

    withdraw = Withdraw.objects.filter(user=user)

    context = {'withdraw':withdraw}
    return render (request, "rate/withdrawal_history.html", context)

@login_required (login_url = "login")
def send_proof(request):
    context = {}
    return render (request, "rate/send_proof.html", context)

@login_required (login_url = "login")
def stock_trading(request, stock_name):
    # You can later fetch real data from a database or API.
    stock_data = {
        'apple': {
            'name': 'Apple Inc.',
            'symbol': 'AAPL',
            'price': 182.13,
            'logo': 'https://logo.clearbit.com/apple.com',
            'description': 'Apple Inc. designs, manufactures, and markets smartphones, computers, and digital services.'
        },
        'tesla': {
            'name': 'Tesla Inc.',
            'symbol': 'TSLA',
            'price': 245.22,
            'logo': 'https://logo.clearbit.com/tesla.com',
            'description': 'Tesla designs and manufactures electric vehicles and clean energy products.'
        },
        'amazon': {
            'name': 'Amazon.com Inc.',
            'symbol': 'AMZN',
            'price': 132.91,
            'logo': 'https://logo.clearbit.com/amazon.com',
            'description': 'Amazon is an e-commerce and cloud computing giant.'
        },
    }

    # Fallback for unknown stock
    stock = stock_data.get(stock_name.lower(), {
        'name': 'Unknown Stock',
        'symbol': stock_name.upper(),
        'price': 0.0,
        'logo': 'https://via.placeholder.com/50',
        'description': 'No information available for this stock.'
    })

    return render(request, 'rate/stock_trading.html', {'stock': stock})

@login_required (login_url = "login")
def crypto_withdrawal(request):
    user = request.user

    withdraw = user.withdraw_set.all()

    if request.method == 'POST':
        data = request.POST
        name = request.POST.get('name')
        wallet_address = request.POST.get('wallet_address')
        amount = request.POST.get('amount')
        date = request.POST.get('date')
        gateway = request.POST.get('gateway')
        status = request.POST.get('status')
        reference = request.POST.get('reference')


        withdraw, created = Withdraw.objects.get_or_create(
            user=user,
            name=name,
            wallet_address=wallet_address,
            amount=amount,
            gateway=gateway,
            status=status,
            date=date,
            reference=reference
            )

        return redirect('pin')

    context = {'withdraw':withdraw}
    return render (request, "rate/crypto_withdrawal.html", context)
    