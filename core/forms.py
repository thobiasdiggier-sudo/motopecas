
from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Produto, CadastrarMoto


class ProdutoForm(ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'preco', 'tipo', 'quantidade']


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
