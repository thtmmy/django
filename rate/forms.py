from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

from .models import *

class CreateUserForm(UserCreationForm):
    password2 = None  # remove the confirm password field

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1']


class DepositForm (ModelForm):
    class Meta:
        model = Deposit
        fields = '__all__'
        exclude = ['user']


class ProfileForm (ModelForm):
    class Meta:
        model = Profile
        fields = '__all__'
        exclude = ['user', 'name']


class WithdrawForm (ModelForm):
    class Meta:
        model = Withdraw
        fields = '__all__'
        exclude = ['user', 'name', 'status']

class PinForm (ModelForm):
    class Meta:
        model = Pin
        fields = '__all__'
        exclude = ['user', 'name']


class WalletForm (ModelForm):
    class Meta:
        model = Wallet
        fields = '__all__'
        exclude = ['user', 'name']