from rest_framework import generics, status
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from .models import Wallet, WalletTransaction
from .serializers import UserWalletSerializer, WalletTransactionSerializer, WalletUpdateSerializer
from decimal import Decimal
from django.db import transaction

User = get_user_model()

class ListUsersAPIView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserWalletSerializer
    # optionally add pagination, filtering

@api_view(['POST'])
def update_wallet(request, user_id):
    """
    Update wallet: operation: add | withdraw | set
    """
    serializer = WalletUpdateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    operation = serializer.validated_data['operation']
    amount = serializer.validated_data['amount']
    remarks = serializer.validated_data.get('remarks', '')

    if amount <= Decimal('0'):
        return Response({"detail": "Amount must be positive."}, status=status.HTTP_400_BAD_REQUEST)

    user = get_object_or_404(User, pk=user_id)
    wallet, created = Wallet.objects.get_or_create(user=user)

    with transaction.atomic():
        if operation == 'add':
            new_balance = wallet.balance + amount
            tx_type = 'credit'
        elif operation == 'withdraw':
            if wallet.balance < amount:
                return Response({"detail": "Insufficient funds."}, status=status.HTTP_400_BAD_REQUEST)
            new_balance = wallet.balance - amount
            tx_type = 'debit'
        elif operation == 'set':
            new_balance = amount
            tx_type = 'set'
        else:
            return Response({"detail": "Unknown operation."}, status=status.HTTP_400_BAD_REQUEST)

        wallet.balance = new_balance
        wallet.save()

        tx = WalletTransaction.objects.create(
            wallet=wallet,
            amount=amount,
            type=tx_type,
            balance_after=new_balance,
            remarks=remarks
        )

    return Response({
        "user_id": user.id,
        "new_balance": wallet.balance,
        "transaction": WalletTransactionSerializer(tx).data
    }, status=status.HTTP_200_OK)

class FetchTransactionsAPIView(generics.ListAPIView):
    serializer_class = WalletTransactionSerializer

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        user = get_object_or_404(User, pk=user_id)
        wallet, created = Wallet.objects.get_or_create(user=user)
        return wallet.transactions.all()
