from django.db.models.deletion import ProtectedError
from django.db import transaction
from django.db.models import F
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from .models import Produto, CadastrarMoto, Pedido
from .forms import ProdutoForm, CadastrarMotoForm, UsuarioCadastroForm, PedidoForm, StatusPedidoForm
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

    erro = None

    if request.method == 'POST':
        try:
            produto.delete()
            return redirect('produtos')

        except ProtectedError:
            erro = 'Este produto não pode ser excluído, pois possui pedidos associados.'

    context = {
        'produto': produto,
        'erro': erro
    }

    return render(request, 'excluir_produto.html', context)

@login_required(login_url='entrar')
def realizar_pedido(request, id):
    if request.user.is_staff:
        raise PermissionDenied

    produto = get_object_or_404(Produto, id=id)

    form = PedidoForm(
        request.POST if request.method == 'POST' else None
    )

    if form.is_valid():
        quantidade = form.cleaned_data['quantidade']

        with transaction.atomic():
            atualizado = Produto.objects.filter(
                id=produto.id,
                quantidade__gte=quantidade
            ).update(
                quantidade=F('quantidade') - quantidade
            )

            if atualizado:
                produto.refresh_from_db()

                pedido = form.save(commit=False)
                pedido.cliente = request.user
                pedido.produto = produto
                pedido.preco_unitario = produto.preco
                pedido.save()

                return redirect('pedidos')

            form.add_error(
                'quantidade',
                'Quantidade solicitada maior que o estoque disponível.'
            )

    produto.refresh_from_db()

    context = {
        'produto': produto,
        'form_pedido': form
    }

    return render(request, 'realizar_pedido.html', context)

@login_required(login_url='entrar')
def pedidos(request):
    if request.user.is_staff:
        Pedidos = Pedido.objects.all()
    else:
        Pedidos = Pedido.objects.filter(cliente=request.user)

    Pedidos = Pedidos.order_by('-data_pedido')

    context = {
        'todos_pedidos': Pedidos
    }

    return render(request, 'pedidos.html', context)

@user_passes_test(verificar_mecanico, login_url='entrar')
def editar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)

    status_atual = pedido.status

    if status_atual not in ['pendente', 'confirmado']:
        raise PermissionDenied

    form = StatusPedidoForm(
        request.POST if request.method == 'POST' else None,
        instance=pedido
    )

    if form.is_valid():
        atualizado = Pedido.objects.filter(
            id=pedido.id,
            status=status_atual
        ).update(
            status=form.cleaned_data['status']
        )

        if atualizado:
            return redirect('pedidos')

        return redirect('pedidos')

    context = {
        'pedido': pedido,
        'form_status': form
    }

    return render(request, 'editar_pedido.html', context)

@login_required(login_url='entrar')
def cancelar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)

    if request.user.is_staff:
        status_permitidos = ['pendente', 'confirmado']
    else:
        if pedido.cliente != request.user:
            raise PermissionDenied

        status_permitidos = ['pendente']

    if pedido.status not in status_permitidos:
        raise PermissionDenied

    if request.method == 'POST':
        with transaction.atomic():
            atualizado = Pedido.objects.filter(
                id=pedido.id,
                status__in=status_permitidos
            ).update(
                status='cancelado'
            )

            if atualizado:
                Produto.objects.filter(
                    id=pedido.produto_id
                ).update(
                    quantidade=F('quantidade') + pedido.quantidade
                )

        return redirect('pedidos')

    context = {
        'pedido': pedido
    }

    return render(request, 'cancelar_pedido.html', context)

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