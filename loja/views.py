from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
import json

from .models import Produto


def loja(request):
    
    lista_produtos = Produto.objects.all()

    context = {
        'titulo': 'Loja do Vinicius e Vitor',
        'usuario': 'Lojinha dos twins',
        'lista': lista_produtos,
    }

    return render(request, 'loja.html', context)

def carrinho(request):
    carrinho = request.session.get('carrinho', {})
    carrinho_items = []
    total = 0
    
    for produto_id, quantidade in carrinho.items():
        produto = get_object_or_404(Produto, pk=produto_id)
        subtotal = produto.preco * quantidade
        total += subtotal
        carrinho_items.append({
            'produto': produto,
            'quantidade': quantidade,
            'subtotal': subtotal
        })
    
    context = {
        'carrinho_items': carrinho_items,
        'total': total
    }
    return render(request, "carrinho.html", context)

@require_POST
def adicionar_carrinho(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    carrinho[str(produto_id)] = carrinho.get(str(produto_id), 0) + 1
    request.session['carrinho'] = carrinho
    
    # Se for requisição AJAX, retorna JSON
    if request.headers.get('Content-Type') == 'application/json':
        return JsonResponse({'success': True})
    
    # Se for formulário normal, adiciona mensagem e redireciona
    produto = get_object_or_404(Produto, pk=produto_id)
    messages.success(request, f'{produto.nome} adicionado ao carrinho!')
    return redirect('loja')

@require_POST  
def remover_carrinho(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    if str(produto_id) in carrinho:
        if carrinho[str(produto_id)] > 1:
            carrinho[str(produto_id)] -= 1
        else:
            del carrinho[str(produto_id)]
    request.session['carrinho'] = carrinho
    
    # Se for requisição AJAX, retorna JSON
    if request.headers.get('Content-Type') == 'application/json':
        return JsonResponse({'success': True})
    
    # Se for formulário normal, redireciona para o carrinho
    return redirect('carrinho')
