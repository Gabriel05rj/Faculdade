
from django.db import models


class Times(models.Model):
    nome = models.CharField(max_length=20)
    estadio = models.BooleanField('Estádio',default=False)
    rEstadio = models.CharField('Em caso de estádio, preencha esse campo com nome dele',max_length=30, blank=True)
    serie = models.CharField('Série',max_length=5,
                            choices=[
                                ('Serie','A'),
                                ('Serie','B'),
                                ('Serie','C'),
                                ('Serie','D'),
                            ]    
                             )
    ativo = models.BooleanField(default=True)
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
        return f'{self.nome}'