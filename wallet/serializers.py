from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Wallet, WalletTransaction

User = get_user_model()

class UserWalletSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source='profile.phone', read_only=True)  # adjust if phone stored elsewhere
    wallet_balance = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name', 'email', 'phone', 'wallet_balance')

    def get_wallet_balance(self, obj):
        if hasattr(obj, 'wallet'):
            return obj.wallet.balance
        return None

class WalletTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WalletTransaction
        fields = ('id', 'amount', 'type', 'balance_after', 'remarks', 'created_at')

class WalletUpdateSerializer(serializers.Serializer):
    operation = serializers.ChoiceField(choices=['add', 'withdraw', 'set'])
    amount = serializers.DecimalField(max_digits=14, decimal_places=2)
    remarks = serializers.CharField(max_length=255, required=False, allow_blank=True)
