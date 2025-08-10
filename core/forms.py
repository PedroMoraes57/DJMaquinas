from .models import Colaboradores, Maquinas
from django import forms

class colaboradorForm(forms.ModelForm):
    class Meta:
        model = Colaboradores
        fields = '__all__'
        widgets = {
            'nome_completo': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'setor': forms.TextInput(attrs={'class': 'form-control'}),
        }

class maquinaForm(forms.ModelForm):
    class Meta:
        model = Maquinas
        fields = '__all__'
        widgets = {
            'nome_maquina': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_patrimonio': forms.NumberInput(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'setor': forms.TextInput(attrs={'class': 'form-control'}),
            'colaborador_responsavel': forms.Select(attrs={'class': 'form-control'}),
        }