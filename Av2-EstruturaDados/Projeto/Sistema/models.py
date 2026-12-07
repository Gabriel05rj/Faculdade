from datetime import timezone

from django.db import models

class Torcedor(models.Model):
    nome = models.CharField(max_length=20)
    sobrenome = models.CharField(50)
    email = models.EmailField()
    telefone = models.models.CharField(max_length=20)
    idade = models.models.CharField(max_length=2)
    endereco =models.CharField(max_lenght = 30)
    cpf = models.CharFieldField(max_lenght=11)
    criacao_data = models.DateTimeField(default=timezone.now)
    ativo = models.BooleanField(default=True)
    genero = models.CharField(
        choices=[
            'Masculino',
            'Feminino',
            'Prefiro não informar',
        ]
    )


    def __str__(self):
        return f'{self.nome} {self.sobrenome} {self.cpf}'

class Times(models.Model):
    nome = models.CharField(max_length=20)
    sigla = models.CharField(max_length=5)
    estadio = models.BooleanField(default=False)
    rEstadio = models.CharField(max_length=30, blank=True)
    serie = models.CharField(max_length=1,
                            choices=[
                                'Serie A',
                                'Serie B',
                                'Serie C',
                                'Serie D',
                            ]    
                             )
    estado = models.CharField(
        choices=[
                    ('Acre', 'AC'),
                    ('Alagoas', 'AL'),
                    ('Amapá', 'AP'),
                    ('Amazonas', 'AM'),
                    ('Bahia', 'BA'),
                    ('Ceará', 'CE'),
                    ('Distrito Federal', 'DF'),
                    ('Espírito Santo', 'ES'),
                    ('Goiás', 'GO'),
                    ('Maranhão', 'MA'),
                    ('Mato Grosso', 'MT'),
                    ('Mato Grosso do Sul', 'MS'),
                    ('Minas Gerais', 'MG'),
                    ('Pará', 'PA'),
                    ('Paraíba', 'PB'),
                    ('Paraná', 'PR'),
                    ('Pernambuco', 'PE'),
                    ('Piauí', 'PI'),
                    ('Rio de Janeiro', 'RJ'),
                    ('Rio Grande do Norte', 'RN'),
                    ('Rio Grande do Sul', 'RS'),
                    ('Rondônia', 'RO'),
                    ('Roraima', 'RR'),
                    ('Santa Catarina', 'SC'),
                    ('São Paulo', 'SP'),
                    ('Sergipe', 'SE'),
                    ('Tocantins', 'TO'),
        ]
    )

    def __str__(self):
        return f'{self.nome} {self.sigla}'

class SocioTorcedor(models.Model):
    torcedor_id = models.ForeignKey(Torcedor,on_delete=models.CASCADE)
    time_id = models.ForeignKey(Times, on_delete=models.CASCADE)
    data_inscricao = models.DateTimeField(default=timezone.now)
    ativo = models.BooleanField(default=True)
    
