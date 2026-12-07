from django.contrib import admin
from Sistema import models



@admin.register(models.Torcedor)
class TorcedorAdmin(admin.ModelAdmin):
    list_display =(  'id','nome','sobrenome','idade', 'telefone' ,'email','cpf','genero','endereco','ativo')


@admin.register(models.Times)
class TimesAdmin(admin.ModelAdmin):
    list_display =('id','nome','serie','estado','estadio','rEstadio','ativo')

@admin.register(models.SocioTorcedor)
class SocioTorcedorAdmin(admin.ModelAdmin):
    list_display =('id','torcedor_id','time_id','data_inscricao','ativo')


