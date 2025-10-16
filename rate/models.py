from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import pre_save, post_save
from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal

class Deposit(models.Model):
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=200, null=True)
    
    deposited_amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, default=Decimal('0.00'))
    trade_bonus = models.DecimalField(max_digits=12, decimal_places=2, null=True, default=Decimal('0.00'))
    total_balance = models.DecimalField(max_digits=12, decimal_places=2, null=True, default=Decimal('0.00'))
    
    currency = models.CharField(max_length=10, null=True, default="$")

    def save(self, *args, **kwargs):
        # Auto-calculate total
        deposited = Decimal(self.deposited_amount or 0)
        bonus = Decimal(self.trade_bonus or 0)
        self.total_balance = deposited + bonus
        super().save(*args, **kwargs)

    def formatted_amount(self):
        return f"{self.currency}{self.deposited_amount:,.2f}"

    def formatted_bonus(self):
        return f"{self.currency}{self.trade_bonus:,.2f}"

    def formatted_total(self):
        return f"{self.currency}{self.total_balance:,.2f}"

    def __str__(self):
        return f"{self.name or self.user.username}'s Deposit — {self.formatted_total()}"


class Profile (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    first_name = models.CharField (max_length = 200, null = True)
    last_name = models.CharField (max_length = 200, null = True)
    email = models.CharField (max_length = 200,  null = True)
    phone_number = models.CharField (max_length = 200, null = True)
    country = models.CharField (max_length = 200, null = True)
    profile_pic = models.ImageField (default = "user.png", null = True, blank = True)


    def __str__(self):
        return str(self.name)


class Withdraw (models.Model):
    user = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField (max_length = 200,  null = True)
    gateway = models.CharField (max_length = 200,  null = True, )
    wallet_address = models.CharField (max_length = 200,  null = True)
    amount = models.CharField (max_length = 200,  null = True)
    status = models.CharField (max_length = 200,  null = True, default = "Pending", )
    date = models.DateTimeField(auto_now_add=True)
    reference = models.CharField (max_length = 200,  null = True )


    def __str__(self):
        return str(self.name)


class Pin (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    pin = models.CharField (max_length = 6, null = True, default = "199913")


    def __str__(self):
        return str(self.name)


class Wallet (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    btc = models.CharField (max_length = 200, null = True, default = "Generating...")
    xpr = models.CharField (max_length = 200, null = True, default = "Generating...")
    eth = models.CharField (max_length = 200, null = True, default = "Generating...")
    usdt = models.CharField (max_length = 200, null = True, default = "Generating...")
    dogecoin = models.CharField (max_length = 200, null = True, default = "Generating...")


    def __str__(self):
        return str(self.name)

