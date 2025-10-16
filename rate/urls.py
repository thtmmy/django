from django.urls import path
from django.conf.urls import handler404
from django.contrib.auth import views as auth_views
from . import views



urlpatterns = [
    path ('', views.index, name = "index"),
    path ('account_funding/', views.account_funding, name = "account_funding"),
    path ('about/', views.about, name = "about"),
    path ('accounts/', views.accounts, name = "accounts"),
    path ('buy_crypto/', views.buy_crypto, name = "buy_crypto"),
    path ('commodities/', views.commodities, name = "commodities"),
    path ('contact/', views.contact, name = "contact"),
    path ('copy_traders/', views.copy_traders, name = "copy_traders"),
    path ('copy_trading/', views.copy_trading, name = "copy_trading"),
    path ('dashboard/', views.dashboard, name = "dashboard"),
    path ('faq/', views.faq, name = "faq"),
    path ('forgot_password/', views.forgot_password, name = "forgot_password"),
    path ('livechat/', views.livechat, name = "livechat"),
    path ('login/', views.loginPage, name = "login"),
    path ('logout/', views.logoutUser, name = "logout"),
    path ('payment_policy/', views.payment_policy, name = "payment_policy"),
    path ('plans/', views.plans, name = "plans"),
    path ('privacy_policy/', views.privacy_policy, name = "privacy_policy"),
    path ('register/', views.register, name = "register"),
    path ('send_funds/', views.send_funds, name = "send_funds"),
    path ('send_proof/', views.send_proof, name = "send_proof"),
    path ('stocks/', views.stocks, name = "stocks"),
    path ('terms/', views.terms, name = "terms"),
    path ('privacy_policy/', views.privacy_policy, name = "privacy_policy"),
    path ('trading_assest/', views.trading_assest, name = "trading_assest"),
    path ('upgrade/', views.upgrade, name = "upgrade"),
    path ('user_profile/', views.user_profile, name = "user_profile"),
    path ('withdraw_my_funds/', views.withdraw_my_funds, name = "withdraw_my_funds"),
    path ('withdraw_trade_bonus/', views.withdraw_trade_bonus, name = "withdraw_trade_bonus"),
    path ('withdrawal_history/', views.withdrawal_history, name = "withdrawal_history"),
    path('stock_trading/<str:stock_name>/', views.stock_trading, name='stock_trading'),
    path ('crypto_withdrawal/', views.crypto_withdrawal, name = "crypto_withdrawal"),
    path ('pin/', views.pin, name = "pin"),  
 ]
