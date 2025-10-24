# core/views.py

from django.http import HttpResponse

def mostra_numero(request, numero):
    """
    Recebe um número capturado pela expressão regular e o exibe.
    O Django converte o valor capturado (que é string) para o tipo esperado.
    """
    
    mensagem = f"Você digitou o número {numero}."
    
    # O valor 'numero' virá como string da URL, mas exibimos ele diretamente.
    return HttpResponse(f"<h1>{mensagem}</h1>")