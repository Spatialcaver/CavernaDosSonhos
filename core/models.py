from django.db import models
from django.utils import timezone

class Assinante(models.Model):
    telegram_id = models.BigIntegerField(unique=True)
    username = models.CharField(max_length=150, null=True, blank=True)
    nome = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    is_ativo = models.BooleanField(default=False)
    data_vencimento = models.DateTimeField(null=True, blank=True)

    def dias_restantes(self):
        if self.data_vencimento:
            delta = self.data_vencimento - timezone.now()
            return max(0, delta.days)
        return 0

    def __str__(self):
        return f"{self.nome} - {'VIP' if self.is_ativo else 'FREE'}"