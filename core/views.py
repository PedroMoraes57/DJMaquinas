from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Colaboradores, Maquinas
from .forms import colaboradorForm, maquinaForm
# Create your views here.

def index(request):
    return render(request, 'index.html')

def cadastro_colaborador(request):
    if request.method == 'POST':
        form = colaboradorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Colaborador cadastrado com sucesso!')
            
            return redirect('cadastro_colaborador')
    else:
        form = colaboradorForm()
    return render(request, 'cadastro_colaborador.html', {'form': form})

def cadastro_maquinas(request, maquina_id=None):
    if maquina_id:
        maquina = get_object_or_404(Maquinas, pk=maquina_id)
    else:
        maquina = None
    if request.method == 'POST':
        form = maquinaForm(request.POST, instance=maquina)
        if form.is_valid():
            form.save()
            messages.success(request, 'Máquina cadastrada com sucesso!')
            return redirect('cadastro_maquina')

    else:
        form = maquinaForm(instance=maquina)
    return render(request, 'cadastro_maquina.html', {'form': form, 'maquina': maquina})

# Editar tarefa redireiona para cadastro_tarefa
def editar_maquinas(request, maquina_id):
    return cadastro_maquinas(request, maquina_id)

def excluir_maquinas(request, maquina_id):
    maquina = get_object_or_404(Maquinas, pk=maquina_id)
    if request.method == 'POST':
        maquina.delete()
        return redirect('gerenciar_maquinas')
    return render(request, 'confirmar_exclusao.html', {'maquina':maquina})

def gerenciar_maquinas(request):
    maquinas = Maquinas.objects.all()
    return render(request, 'gerenciar_maquinas.html', {'maquinas': maquinas})