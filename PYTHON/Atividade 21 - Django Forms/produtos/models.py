from django.db import models


class Produto(models.Model):
    CATEGORIAS = [
        ('informatica', 'Informática'),
        ('eletronicos', 'Eletrônicos'),
        ('vestuario',  'Vestuário'),
    ]

    nome       = models.CharField(max_length=100)
    marca      = models.CharField(max_length=100)
    preco      = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.IntegerField()
    categoria  = models.CharField(max_length=20, choices=CATEGORIAS)
    criado_em  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

    @property
    def total_estoque(self):
        """preço × quantidade"""
        return self.preco * self.quantidade