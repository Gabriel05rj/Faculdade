

from django.db import models
from django.utils import timezone


class Torcedor(models.Model):
    nome = models.CharField(max_length=20)
    sobrenome = models.CharField(max_length=50)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    idade = models.CharField(max_length=3)
    endereco = models.CharField('Endereço',max_length = 30)
    cpf = models.CharField(max_length=11)
    criacao_data = models.DateTimeField(default=timezone.now)
    ativo = models.BooleanField(default=True)
    genero = models.CharField('Gênero',
        choices=[
            ('M','Masculino'),
            ('F','Feminino'),
            ('Prefiro não informar','Prefiro não informar'),
        ]
    )


    def __str__(self):
        return f'Nome: {self.nome} | Sobrenome: {self.sobrenome} | CPF: {self.cpf}'