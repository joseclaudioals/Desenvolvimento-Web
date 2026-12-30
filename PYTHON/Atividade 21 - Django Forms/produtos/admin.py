from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'marca', 'preco', 'quantidade', 'categoria')
    list_filter = ('categoria', 'marca')
    search_fields = ('nome', 'marca')