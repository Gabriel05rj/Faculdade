
from django.utils import timezone
from django.db import models

from Sistema.models import Times, Torcedor

class SocioTorcedor(models.Model):
    torcedor_id = models.ForeignKey(Torcedor,on_delete=models.CASCADE)
    time_id = models.ForeignKey(Times, on_delete=models.CASCADE)
    data_inscricao = models.DateTimeField('Data da Inscrição',default=timezone.now)
    ativo = models.BooleanField(default=True)