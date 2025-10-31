from datetime import date

# ======== ESTOQUE ========
estoque = [
    {"id": 101, "nome": "Leite", "categoria": "Laticínio", 
     "preco_venda": 5.0, "lotes": [
        {"qtd": 20, "validade": "2025-11-10"},
        {"qtd": 30, "validade": "2025-11-15"}]},
    {"id": 102, "nome": "Maçã", "categoria": "Hortifruti", 
     "preco_venda": 10.0, "lotes": [{"qtd": 25, "validade": "2025-11-20"}]},
    {"id": 103, "nome": "Sabão", "categoria": "Limpeza", 
     "preco_venda": 3.0, "lotes": [{"qtd": 40, "validade": "2026-01-01"}]},
]

# ======== FUNÇÕES DE ESTOQUE ========
def listar_estoque():
    print("\n=== ESTOQUE ATUAL ===")
    for p in estoque:
        total = sum(l["qtd"] for l in p["lotes"])
        print(f"{p['nome']} - Total: {total} un - Lotes: {p['lotes']}")

def adicionar_produto_estoque(id_produto, qtd, validade):
    for p in estoque:
        if p["id"] == id_produto:
            p["lotes"].append({"qtd": qtd, "validade": validade})
            print(f"Lote adicionado a {p['nome']}.")
            return
    print("Produto não encontrado.")

def vender_produto(nome, qtd):
    for p in estoque:
        if p["nome"] == nome:
            p["lotes"].sort(key=lambda x: x["validade"])
            a_vender = qtd
            for lote in p["lotes"]:
                if a_vender == 0: break
                vendidas = min(lote["qtd"], a_vender)
                lote["qtd"] -= vendidas
                a_vender -= vendidas
            p["lotes"] = [l for l in p["lotes"] if l["qtd"] > 0]
            print(f"Venda concluída: {qtd}x {nome}")
            return
    print("Produto não encontrado.")

def verificar_vencidos(data_hoje):
    preju = 0
    for p in estoque:
        novos = []
        for l in p["lotes"]:
            if l["validade"] < data_hoje:
                preju += l["qtd"] * p["preco_venda"]
            else:
                novos.append(l)
        p["lotes"] = novos
    print(f"Produtos vencidos removidos. Prejuízo: R${preju:.2f}")

# ======== CARRINHO E CAIXA ========
def calcular_preco_final(carrinho, cupom=None):
    total = 0
    hortifruti_itens = {p["nome"] for p in carrinho if p["categoria"] == "Hortifruti"}
    for p in carrinho:
        nome, cat, preco, qtd = p["nome"], p["categoria"], p["preco_venda"], p["qtd"]
        if cat == "Laticínio": qtd -= qtd // 3  # Leve 3 Pague 2
        subtotal = qtd * preco
        if cat == "Hortifruti" and len(hortifruti_itens) >= 2: subtotal *= 0.9
        total += subtotal
    if cupom == "DESC15": total *= 0.85
    return round(total, 2)

# ======== TESTE DO SISTEMA ========
if __name__ == "__main__":
    listar_estoque()
    vender_produto("Leite", 25)
    adicionar_produto_estoque(101, 15, "2025-12-01")
    verificar_vencidos("2025-11-12")

    carrinho = [
        {"nome": "Leite", "preco_venda": 5.0, "qtd": 4, "categoria": "Laticínio"},
        {"nome": "Maçã", "preco_venda": 10.0, "qtd": 2, "categoria": "Hortifruti"},
        {"nome": "Sabão", "preco_venda": 3.0, "qtd": 5, "categoria": "Limpeza"}
    ]
    print("\nTotal com cupom DESC15:", calcular_preco_final(carrinho, "DESC15"))
