from django.db import models

# Create your models here.

class Colaboradores(models.Model):
    nome_completo = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    setor_colaborador = models.CharField(max_length=50)

    def __str__(self):
        return self.nome_completo

class Maquinas(models.Model):
    nome_maquina = models.CharField(max_length=100)
    numero_patrimonio = models.PositiveIntegerField(unique=True)
    modelo = models.CharField(max_length=50)
    setor_maquina = models.CharField(max_length=50)
    colaborador_responsavel = models.ForeignKey(Colaboradores, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome_maquina


