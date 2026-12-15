
from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Produto, CadastrarMoto, Pedido


class ProdutoForm(ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'preco', 'tipo', 'quantidade']

class PedidoForm(ModelForm):
    class Meta:
        model = Pedido
        fields = ['quantidade']

class StatusPedidoForm(ModelForm):
    class Meta:
        model = Pedido
        fields = ['status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance.status == 'pendente':
            self.fields['status'].choices = [
                ('confirmado', 'Confirmado')
            ]

        elif self.instance.status == 'confirmado':
            self.fields['status'].choices = [
                ('concluido', 'Concluído')
            ]

        else:
            self.fields['status'].choices = []

class CadastrarMotoForm(ModelForm):
    class Meta:
        model = CadastrarMoto
        fields = [
            'cliente',
            'modelo',
            'quilometragem',
            'ano',
            'problema',
            'preco',
            'status'
        ]

class UsuarioCadastroForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
            'password1',
            'password2'
        ]
