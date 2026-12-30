from django.shortcuts import render

def painel(request):
    alunos = [
        {'nome': 'João', 'nota': 8.5},
        {'nome': 'Maria', 'nota': 9.5},
        {'nome': 'Pedro', 'nota': 4.0},
        {'nome': 'Ana', 'nota': 6.0},
        {'nome': 'Carlos', 'nota': 3.5},
    ]

    return render(request, 'painel/index.html', {
        'alunos': alunos
    })