
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class Produto(models.Model):
    nome = models.CharField('Nome do Produto', max_length=100)

    preco = models.DecimalField(
        'Preço do Produto',
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    tipo = models.CharField('Tipo do Produto', max_length=100)

    quantidade = models.IntegerField(
        'Quantidade do Produto',
        default=0,
        validators=[MinValueValidator(0)]
    )


class CadastrarMoto(models.Model):

    STATUS_CHOICES = [
        ('aguardando', 'Aguardando conserto'),
        ('em_conserto', 'Em conserto'),
        ('aguardando_pecas', 'Aguardando peças'),
        ('concluido', 'Concluído'),
    ]

    modelo = models.CharField('Modelo da moto', max_length=100)
    quilometragem = models.DecimalField('Quilometragem da moto', max_digits=8, decimal_places=2)
    ano = models.SmallIntegerField('Ano da moto')
    problema = models.CharField('Problema(s) da moto', max_length=100)

    cliente = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        verbose_name='Cliente',
        null=True,
        limit_choices_to={'is_staff': False, 'is_active': True}
    )

    preco = models.DecimalField(
        'Preço do conserto',
        max_digits=8,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)]
    )

    status = models.CharField(
        'Status do conserto',
        max_length=20,
        choices=STATUS_CHOICES,
        default='aguardando'
    )

class Pedido(models.Model):

    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('confirmado', 'Confirmado'),
        ('concluido', 'Concluído'),
        ('cancelado', 'Cancelado'),
    ]

    cliente = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        verbose_name='Cliente',
        limit_choices_to={'is_staff': False, 'is_active': True}
    )

    produto = models.ForeignKey(
        Produto,
        on_delete=models.PROTECT,
        verbose_name='Produto'
    )

    quantidade = models.IntegerField(
        'Quantidade',
        validators=[MinValueValidator(1)]
    )

    preco_unitario = models.DecimalField(
        'Preço unitário',
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    data_pedido = models.DateTimeField(
        'Data do pedido',
        auto_now_add=True
    )

    status = models.CharField(
        'Status do pedido',
        max_length=20,
        choices=STATUS_CHOICES,
        default='pendente'
    )

    def valor_total(self):
        return self.preco_unitario * self.quantidade