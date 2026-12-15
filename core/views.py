from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from .models import Produto, CadastrarMoto
from .forms import ProdutoForm, CadastrarMotoForm, UsuarioCadastroForm
from django.core.exceptions import PermissionDenied

def verificar_mecanico(usuario):
    if not usuario.is_authenticated:
        return False

    if not usuario.is_staff:
        raise PermissionDenied

    return True

def inicial(request):
    return render(request, 'index.html')

def produtos(request):
    Produtos = Produto.objects.all()
    context = {
        'todos_produtos': Produtos
    }
    return render(request, 'produtos.html', context)


@login_required(login_url='entrar')
def conserto(request):
    if request.user.is_staff:
        Conserto = CadastrarMoto.objects.all()
    else:
        Conserto = CadastrarMoto.objects.filter(cliente=request.user)

    context = {
        'todos_conserto': Conserto
    }
    return render(request, 'conserto.html', context)


@user_passes_test(verificar_mecanico, login_url='entrar')

def cadastrar_produtos(request):
    form = ProdutoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('produtos')

    context = {
        'form_produto': form
    }
    return render(request, 'cadastrar_produtos.html', context)


@user_passes_test(verificar_mecanico, login_url='entrar')

def cadastrar_motos(request):
    form = CadastrarMotoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('conserto')

    context = {
        'form_cadastrarMotos': form
    }
    return render(request, 'cadastrar_motos.html', context)

@user_passes_test(verificar_mecanico, login_url='entrar')
def editar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    form = ProdutoForm(
        request.POST or None,
        instance=produto
    )

    if form.is_valid():
        form.save()
        return redirect('produtos')

    context = {
        'form_produto': form
    }
    return render(request, 'editar_produto.html', context)

@user_passes_test(verificar_mecanico, login_url='entrar')
def excluir_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        produto.delete()
        return redirect('produtos')

    context = {
        'produto': produto
    }
    return render(request, 'excluir_produto.html', context)

@user_passes_test(verificar_mecanico, login_url='entrar')
def editar_conserto(request, id):
    conserto = get_object_or_404(CadastrarMoto, id=id)

    form = CadastrarMotoForm(
        request.POST or None,
        instance=conserto
    )

    if form.is_valid():
        form.save()
        return redirect('conserto')

    context = {
        'form_cadastrarMotos': form
    }
    return render(request, 'editar_conserto.html', context)


@user_passes_test(verificar_mecanico, login_url='entrar')
def excluir_conserto(request, id):
    conserto = get_object_or_404(CadastrarMoto, id=id)

    if request.method == 'POST':
        conserto.delete()
        return redirect('conserto')

    context = {
        'conserto': conserto
    }
    return render(request, 'excluir_conserto.html', context)


def cadastro(request):
    form = UsuarioCadastroForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('entrar')

    context = {
        'form': form
    }
    return render(request, 'cadastro.html', context)

def entrar(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            login(request, usuario)
            return redirect('perfil')

        context = {
            'erro': 'Usuário ou senha inválidos.'
        }
        return render(request, 'login.html', context)

    return render(request, 'login.html')

@require_POST
@login_required
def sair(request):
    logout(request)
    return redirect('inicial')

@login_required(login_url='entrar')
def perfil(request):
    return render(request, 'perfil.html')