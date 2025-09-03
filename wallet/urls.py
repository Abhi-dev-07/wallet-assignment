from django.urls import path
from .views import ListUsersAPIView, update_wallet, FetchTransactionsAPIView

urlpatterns = [
    path('users/', ListUsersAPIView.as_view(), name='list-users'),
    path('wallets/<int:user_id>/update/', update_wallet, name='update-wallet'),
    path('users/<int:user_id>/transactions/', FetchTransactionsAPIView.as_view(), name='fetch-transactions'),
]
