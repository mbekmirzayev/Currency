from django.urls import path
from .views import CurrencyListView, ExchangeView

urlpatterns = [
    path('rates', CurrencyListView.as_view(), name='currency-list'),

    path('convert', ExchangeView.as_view(), name='currency-convert'),
]
