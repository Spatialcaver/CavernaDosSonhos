from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Assinante
import mercadopago
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

class PaymentWebhookView(APIView):
    def post(self, request):
        # 1. Pegar o ID do pagamento que o MP enviou
        data = request.data
        if data.get("action") == "payment.updated":
            payment_id = data["data"]["id"]
            
            # 2. Consultar status no Mercado Pago
            sdk = mercadopago.SDK(settings.MP_ACCESS_TOKEN)
            payment_info = sdk.payment().get(payment_id)
            
            if payment_info["response"]["status"] == "approved":
                # 3. Lógica para identificar o usuário (via e-mail ou external_reference)
                email = payment_info["response"]["payer"]["email"]
                assinante = Assinante.objects.get(email=email)
                
                # 4. Ativar assinatura
                assinante.is_ativo = True
                assinante.data_vencimento = timezone.now() + timedelta(days=30)
                assinante.save()
                
                # TODO: Chamar função para enviar link do grupo via Telegram
                
        return Response(status=200)