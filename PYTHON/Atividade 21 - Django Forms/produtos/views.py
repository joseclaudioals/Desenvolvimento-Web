from decimal import Decimal, InvalidOperation
from django.shortcuts import render
from .models import Produto


def cadastrar_produto(request):
    erro = None

    if request.method == 'POST':
        # Recupera cada campo explicitamente com request.POST.get()
        nome       = request.POST.get('nome', '').strip()
        marca      = request.POST.get('marca', '').strip()
        preco_raw  = request.POST.get('preco', '').strip().replace(',', '.')
        qtd_raw    = request.POST.get('quantidade', '').strip()
        categoria  = request.POST.get('categoria', '').strip()

        # Validação básica de tipos
        try:
            preco = Decimal(preco_raw)
            quantidade = int(qtd_raw)
        except (InvalidOperation, ValueError):
            erro = 'Preço ou quantidade inválidos.'
        else:
            categorias_validas = dict(Produto.CATEGORIAS)
            if not (nome and marca):
                erro = 'Nome e marca são obrigatórios.'
            elif categoria not in categorias_validas:
                erro = 'Categoria inválida.'
            elif preco <= 0 or quantidade < 0:
                erro = 'Preço deve ser positivo e quantidade não negativa.'
            else:
                Produto.objects.create(
                    nome=nome,
                    marca=marca,
                    preco=preco,
                    quantidade=quantidade,
                    categoria=categoria,
                )

    # Lista todos os produtos (mais recentes primeiro)
    produtos = Produto.objects.all().order_by('-criado_em')

    # Total geral do estoque (preço × qtd somado de todos)
    total_geral = sum((p.total_estoque for p in produtos), Decimal('0'))

    return render(request, 'produtos/index.html', {
        'produtos': produtos,
        'total_geral': total_geral,
        'erro': erro,
    })