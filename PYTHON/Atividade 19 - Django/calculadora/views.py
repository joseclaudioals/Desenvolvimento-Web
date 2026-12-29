from django.shortcuts import render

def calcular(request):
    context = {}

    if request.method == 'POST':
        carro = request.POST.get('carro', '').strip()
        valor_raw = request.POST.get('valor', '').replace(',', '.')
        km_atual_raw = request.POST.get('km_atual', '').replace(',', '.')
        combustivel = request.POST.get('combustivel', 'alcool')

        try:
            valor = float(valor_raw)
            km_atual = float(km_atual_raw)

            if combustivel == 'alcool':
                preco_litro = 3.15
                km_por_litro = 10.5
            else:
                preco_litro = 4.05
                km_por_litro = 12.5

            litros = valor / preco_litro
            km_rodar = int(litros * km_por_litro)
            km_final = int(round(km_atual + km_rodar))

            valor_formatado = f"{valor:.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
            km_rodar_formatado = f"{km_rodar:,}".replace(',','.')
            km_final_formatado = f"{km_final:,}".replace(',', '.')

            context = {
                'mostrar_resultado': True,
                'carro': carro,
                'valor': valor_formatado,
                'km_rodar': km_rodar_formatado,
                'km_final': km_final_formatado,
                'carro_input': carro,
                'valor_input': valor_raw,
                'km_atual_input': km_atual,
                'combustivel_selecionado': combustivel,
            }

        except (ValueError, ZeroDivisionError):
            context = {'erro': 'Informe valores numéricos válidos'}

    return render(request, 'calculadora/index.html', context)