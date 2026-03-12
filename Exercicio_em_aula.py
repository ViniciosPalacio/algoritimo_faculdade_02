produtos = [] # todos os dados ficam só na memória 
def adicionar_produto():
    nome = input("Nome do produto: ")
    categoria = input("Categoria (lanche, bebida, café...): ")
    preco = float(input("Preço: "))
    estoque = int(input("Estoque inicial: "))
    produtos.append({"nome": nome, "categoria": categoria, "preco": preco, "estoque":
    estoque})
    print(" Produto cadastrado!")
def listar_cardapio():
    print("\n=== CARDÁPIO CAMPUSBITE ===")
    for p in produtos:
        print(f"{p['nome']} | {p['categoria']} | R${p['preco']:.2f} | Estoque: {p['estoque']}")
def buscar_produto():
    termo = input("Buscar por nome ou categoria: ").lower()
    for p in produtos:
        if termo in p['nome'].lower() or termo in p['categoria'].lower():
            print(p)
def registrar_venda():
    nome = input("Nome do produto vendido: ")
    qtd = int(input("Quantidade: "))
    for p in produtos:
        if p['nome'].lower() == nome.lower():
            if p['estoque'] >= qtd:
                p['estoque'] -= qtd
                total = p['preco'] * qtd
                print(f" Venda realizada! Total: R${total:.2f}")
                print(f"Estoque restante: {p['estoque']}")
        else:
            print(" Estoque insuficiente!")
        return
    print("Produto não encontrado!")
def gerar_html():
    html = '''<!DOCTYPE html>
    <html>
    <head><meta charset="utf-8"><title>CampusBite - Cardápio</title>
    <style>body{background:#f4f4f4;font-family:Arial;text-align:center;}
    h1{color:#d32f2f;} table{margin:auto;border-collapse:collapse;width:80%;}
    th,td{padding:12px;border:1px solid #ccc;} th{background:#d32f2f;color:white;}</style>
    </head>
    <body><h1> CampusBite - Cardápio Universitário</h1>
    <table><tr><th>Produto</th><th>Categoria</th><th>Preço</th><th>Estoque</th></tr>'''
    for p in produtos:
        html += f"<tr><td>{p['nome']}</td><td>{p['categoria']}</td><td>R${p['preco']:.2f}</td><td>{p['estoque']}</td></tr>"
        html += "</table></body></html>"
    print("\n=== CÓDIGO HTML GERADO ===")
    print(html)
    print("\n Copie TODO o texto acima e cole em um arquivo novo chamado cardapio.html")
    print("Abra esse arquivo no navegador para ver o cardápio bonito!")
    # Menu principal
    while True:
        print("\n=== CAMPUSBITE ===")
        print("1. Cadastrar produto")
        print("2. Listar cardápio")
        print("3. Buscar produto")
        print("4. Registrar venda")
        print("5. Gerar catálogo HTML")
        print("0. Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            adicionar_produto()
        elif opcao == "2":
            listar_cardapio()
        elif opcao == "3":
            buscar_produto()
        elif opcao == "4":
            registrar_venda()
        elif opcao == "5":
            gerar_html()
        elif opcao == "0":
            print("Até logo! ")
            break
gerar_html()