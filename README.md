# Loja-Virtual-1.0
Loja virtual simulada em Python, Flet e SQLite. Projeto de estudo, sem fins comerciais, que roda offline.

## Funcionalidades
- Cadastro, login e modo visitante
- Catálogo com busca, filtros e ordenação
- Carrinho com controle de estoque
- Cupom de desconto (`NATAL`, 50%)
- Pagamento simulado (Pix, cartão e boleto)
- Histórico de compras e avaliação por estrelas

## Tecnologias
Python, Flet e SQLite.

## Como rodar
```
pip install flet
python iniciar.py
```

## Estrutura
- `dados/`: acesso ao banco
- `servicos/`: regras da loja 
- `interface/`: telas e design

O catálogo volta ao padrão a cada inicialização. Usuários, pedidos e avaliações são mantidos.

