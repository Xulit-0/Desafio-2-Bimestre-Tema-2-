def ler_codigo_novo(registros, rotulo):
    """Lê o código de cadastro e retorna None se ele for inválido ou estiver em uso."""
    codigo = input(f"Código do {rotulo}: ").strip()
    if not codigo.isascii() or not codigo.isdecimal():
        print("Código inválido: digite apenas algarismos de 0 a 9. Tente novamente.")
        input("Pressione Enter para voltar ao menu...")
        return None
    if buscar_por_codigo(registros, codigo) is not None:
        print(f"Dados inválidos: o código {codigo} já está cadastrado. Use um código diferente e tente novamente.")
        input("Pressione Enter para voltar ao menu...")
        return None
    return codigo


def cadastrar_livro(livros):
    """Lê, valida e acrescenta um livro ao catálogo."""
    print("Você escolheu cadastrar livro")
    codigo = ler_codigo_novo(livros, "livro")
    if codigo is None:
        return

    livro = {
        "codigo": codigo,
        "titulo": input("Título do livro: ").strip(),
        "autor": input("Nome do autor: ").strip(),
        "categoria": input("Categoria: ").strip(),
    }
    try:
        total = int(input("Quantidade total de exemplares: "))
    except ValueError:
        print("Digite um número inteiro para a quantidade.")
        input("Pressione Enter para voltar ao menu...")
    else:
        if not all(livro.values()):
            print("Preencha todos os campos do livro.")
        elif total <= 0:
            print("A quantidade precisa ser maior que zero.")
            input("Pressione Enter para voltar ao menu...")
        else:
            livro["total"] = total
            livro["disponiveis"] = total
            livros.append(livro)
            print(f'{livro["titulo"]} cadastrado com {total} exemplar(es).')


def cadastrar_usuario(usuarios):
    """Lê, valida e acrescenta um usuário à lista."""
    print("Você escolheu cadastrar usuário")
    codigo = ler_codigo_novo(usuarios, "usuário")
    if codigo is None:
        return

    usuario = {
        "codigo": codigo,
        "nome": input("Nome completo: ").strip(),
        "tipo": input("Tipo (estudante, professor ou funcionário): ").strip().lower(),
        "curso_setor": input("Curso ou setor: ").strip(),
    }

    if not all(usuario.values()):
        print("Preencha todos os campos do usuário.")
    elif usuario["tipo"] not in TIPOS_USUARIO:
        print("Escolha estudante, professor ou funcionário.")
    else:
        usuario["emprestimos"] = 0
        usuarios.append(usuario)
        print(f'{usuario["nome"]} foi cadastrado com sucesso.')


def listar_livros(livros):
    """Exibe os livros atualmente cadastrados."""
    if not livros:
        print("Nenhum livro cadastrado.")
    else:
        for livro in livros:
            print(f'\nCódigo: {livro["codigo"]}')
            print(f'Título: {livro["titulo"]}')
            print(f'Autor: {livro["autor"]}')
            print(f'Categoria: {livro["categoria"]}')
            print(f'Total de exemplares: {livro["total"]}')
            print(f'Exemplares disponíveis: {livro["disponiveis"]}')


def listar_usuarios(usuarios):
    """Exibe os usuários atualmente cadastrados."""
    if not usuarios:
        print("Nenhum usuário cadastrado.")
    else:
        for usuario in usuarios:
            print(f'\nCódigo: {usuario["codigo"]}')
            print(f'Nome: {usuario["nome"]}')
            print(f'Tipo: {usuario["tipo"]}')
            print(f'Curso ou setor: {usuario["curso_setor"]}')


def buscar_por_codigo(registros, codigo):
    """Retorna o primeiro cadastro com o código informado, ou None."""
    for registro in registros:
        if registro["codigo"] == codigo:
            return registro
    return None


def realizar_emprestimo(livros, usuarios, emprestimos):
    """Registra a movimentação e atualiza disponibilidade e contador."""
    usuario = buscar_por_codigo(usuarios, input("Código do usuário: ").strip())
    if usuario is None:
        print("Usuário não encontrado.")
        return

    livro = buscar_por_codigo(livros, input("Código do livro: ").strip())
    if livro is None:
        print("Livro não encontrado.")
        return
    if livro["disponiveis"] == 0:
        print("Nenhum exemplar disponível para empréstimo.")
        return

    try:
        dias = int(input("Quantidade de dias do empréstimo: "))
    except ValueError:
        print("Digite um número inteiro para os dias.")
        return
    if dias <= 0:
        print("A quantidade de dias precisa ser maior que zero.")
        return

    emprestimos.append({
        "usuario": usuario,
        "livro": livro,
        "dias": dias,
        "ativo": True,
    })
    livro["disponiveis"] -= 1
    usuario["emprestimos"] += 1
    print(f'Empréstimo registrado por {dias} dia(s).')


def realizar_devolucao(emprestimos):
    """Encerra o empréstimo ativo mais antigo que corresponde aos códigos."""
    codigo_usuario = input("Código do usuário: ").strip()
    codigo_livro = input("Código do livro: ").strip()

    for emprestimo in emprestimos:
        if (
            emprestimo["ativo"]
            and emprestimo["usuario"]["codigo"] == codigo_usuario
            and emprestimo["livro"]["codigo"] == codigo_livro
        ):
            livro = emprestimo["livro"]
            livro["disponiveis"] += 1
            emprestimo["ativo"] = False
            print("Devolução registrada.")
            return

    print("Nenhum empréstimo ativo encontrado para esse usuário e livro.")


def consultar_livro(livros, recursiva=False):
    """Exibe a ficha e a disponibilidade usando a busca escolhida."""
    codigo = input("Código do livro: ").strip()
    livro = buscar_livro_recursivo(livros, codigo) if recursiva else buscar_por_codigo(livros, codigo)
    if livro is None:
        print("Livro não encontrado.")
        return

    print(f'Código: {livro["codigo"]}')
    print(f'Título: {livro["titulo"]}')
    print(f'Autor: {livro["autor"]}')
    print(f'Categoria: {livro["categoria"]}')
    print(f'Total de exemplares: {livro["total"]}')
    print(f'Exemplares disponíveis: {livro["disponiveis"]}')
    print(f'Exemplares emprestados: {livro["total"] - livro["disponiveis"]}')


def resumo_biblioteca(livros, usuarios, emprestimos):
    """Mostra os totais atuais de cadastros e disponibilidade."""
    disponiveis = 0
    emprestados = 0
    ativos = 0
    for livro in livros:
        disponiveis += livro["disponiveis"]
        emprestados += livro["total"] - livro["disponiveis"]
    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            ativos += 1

    print(f'Livros cadastrados: {len(livros)}')
    print(f'Usuários cadastrados: {len(usuarios)}')
    print(f'Empréstimos ativos: {ativos}')
    print(f'Total de exemplares disponíveis: {disponiveis}')
    print(f'Total de exemplares emprestados: {emprestados}')


TIPOS_USUARIO = ("estudante", "professor", "funcionário")


def alterar_livro(livros):
    """Atualiza os dados do livro, preservando seu código e os empréstimos ativos."""
    livro = buscar_por_codigo(livros, input("Código do livro: ").strip())
    if livro is None:
        print("Livro não encontrado.")
        return

    titulo = input("Novo título: ").strip()
    autor = input("Novo autor: ").strip()
    categoria = input("Nova categoria: ").strip()
    try:
        total = int(input("Nova quantidade total: "))
    except ValueError:
        print("Digite um número inteiro para a quantidade.")
        input("Pressione Enter para voltar ao menu...")
        return

    emprestados = livro["total"] - livro["disponiveis"]
    if not all((titulo, autor, categoria)):
        print("Preencha todos os campos do livro.")
    elif total <= 0 or total < emprestados:
        print("A quantidade deve ser positiva e cobrir os exemplares emprestados.")
        input("Pressione Enter para voltar ao menu...")
    else:
        livro.update(titulo=titulo, autor=autor, categoria=categoria,
                     total=total, disponiveis=total - emprestados)
        print("Livro alterado.")


def alterar_usuario(usuarios):
    """Atualiza nome, tipo e vínculo, preservando código e contador."""
    usuario = buscar_por_codigo(usuarios, input("Código do usuário: ").strip())
    if usuario is None:
        print("Usuário não encontrado.")
        return

    nome = input("Novo nome: ").strip()
    tipo = input("Novo tipo (estudante, professor ou funcionário): ").strip().lower()
    curso_setor = input("Novo curso ou setor: ").strip()
    if not all((nome, tipo, curso_setor)):
        print("Preencha todos os campos do usuário.")
    elif tipo not in TIPOS_USUARIO:
        print("Escolha estudante, professor ou funcionário.")
    else:
        usuario.update(nome=nome, tipo=tipo, curso_setor=curso_setor)
        print("Usuário alterado.")


def excluir_cadastro(registros, emprestimos, campo, rotulo):
    """Remove um cadastro após confirmação, se não houver empréstimo ativo."""
    registro = buscar_por_codigo(registros, input(f"Código do {rotulo}: ").strip())
    if registro is None:
        print(f"Código de {rotulo} não encontrado.")
        return
    if any(e["ativo"] and e[campo] is registro for e in emprestimos):
        print(f"Não é possível excluir {rotulo} com empréstimo ativo.")
        return
    if input("Confirma a exclusão? (s/n): ").strip().lower() != "s":
        print("Exclusão cancelada.")
        return
    registros.remove(registro)
    print(f"Cadastro de {rotulo} excluído.")


def construir_matriz(usuarios, livros, emprestimos):
    """Retorna os rótulos de usuários e livros e a matriz dos cadastros atuais."""
    linhas = [usuario["codigo"] for usuario in usuarios]
    colunas = [livro["codigo"] for livro in livros]
    matriz = [[0 for livro in livros] for usuario in usuarios]
    linha_por_usuario = {id(usuario): i for i, usuario in enumerate(usuarios)}
    coluna_por_livro = {id(livro): i for i, livro in enumerate(livros)}
    for emprestimo in emprestimos:
        linha = linha_por_usuario.get(id(emprestimo["usuario"]))
        coluna = coluna_por_livro.get(id(emprestimo["livro"]))
        if linha is not None and coluna is not None:
            matriz[linha][coluna] += 1
    return linhas, colunas, matriz


def mostrar_matriz(usuarios, livros, emprestimos):
    """Exibe a matriz com uma linha por usuário e os totais de cada eixo."""
    linhas, colunas, matriz = construir_matriz(usuarios, livros, emprestimos)
    if not linhas or not colunas:
        print("Cadastre pelo menos um usuário e um livro para exibir a matriz.")
        return

    totais_colunas = [0] * len(colunas)
    largura = max(8, max(len(codigo) for codigo in linhas + colunas), len(str(len(emprestimos))))
    print(" | ".join(campo.rjust(largura) for campo in ["Usuário", *colunas, "Total"]))
    for indice, linha in enumerate(matriz):
        total_linha = 0
        for coluna, quantidade in enumerate(linha):
            total_linha += quantidade
            totais_colunas[coluna] += quantidade
        campos = [linhas[indice], *linha, total_linha]
        print(" | ".join(str(campo).rjust(largura) for campo in campos))
    print(" | ".join(str(campo).rjust(largura) for campo in ["Total", *totais_colunas, sum(totais_colunas)]))


def buscar_livro_recursivo(livros, codigo, indice=0):
    """Busca a partir de indice e retorna a ficha encontrada ou None."""
    if indice >= len(livros):
        return None
    if livros[indice]["codigo"] == codigo:
        return livros[indice]
    return buscar_livro_recursivo(livros, codigo, indice + 1)


def somar_emprestimos_recursivo(quantidades, indice=0):
    """Soma recursivamente os valores a partir de indice; lista vazia soma zero."""
    if indice >= len(quantidades):
        return 0
    return quantidades[indice] + somar_emprestimos_recursivo(quantidades, indice + 1)


def contar_por_registro(registros, emprestimos, campo):
    """Retorna um contador para cada cadastro atual, na ordem da lista."""
    # A ficha identifica o cadastro mesmo se um código excluído for reutilizado.
    posicoes = {id(registro): i for i, registro in enumerate(registros)}
    quantidades = [0] * len(registros)
    for emprestimo in emprestimos:
        indice = posicoes.get(id(emprestimo[campo]))
        if indice is not None:
            quantidades[indice] += 1
    return quantidades


def chave_ranking(entrada):
    """Prioriza mais empréstimos, depois título e código em ordem crescente."""
    livro, quantidade = entrada
    return -quantidade, livro["titulo"].casefold(), livro["codigo"]


def montar_ranking(livros, emprestimos):
    """Monta uma lista nova e a ordena por inserção, preservando o catálogo."""
    quantidades = contar_por_registro(livros, emprestimos, "livro")
    ranking = list(zip(livros, quantidades))
    for indice in range(1, len(ranking)):
        entrada = ranking[indice]
        anterior = indice - 1
        while anterior >= 0 and chave_ranking(entrada) < chave_ranking(ranking[anterior]):
            ranking[anterior + 1] = ranking[anterior]
            anterior -= 1
        ranking[anterior + 1] = entrada
    return ranking


def mostrar_ranking(livros, emprestimos):
    """Imprime posição, código, título, autor e quantidade de cada livro."""
    ranking = montar_ranking(livros, emprestimos)
    if not ranking:
        print("Nenhum livro cadastrado.")
        return
    for posicao, (livro, quantidade) in enumerate(ranking, start=1):
        print(f'{posicao}. {livro["codigo"]} | {livro["titulo"]} | {livro["autor"]} | {quantidade} empréstimo(s)')


def destaques(livros, usuarios, emprestimos):
    """Retorna título mais e menos emprestado e nome do usuário mais ativo."""
    com_emprestimo = [(livro, quantidade) for livro, quantidade in montar_ranking(livros, emprestimos) if quantidade > 0]
    maior = menor = usuario_destaque = "Sem dados"
    if com_emprestimo:
        maior = com_emprestimo[0][0]["titulo"]
        menor = min(com_emprestimo, key=lambda entrada: (entrada[1], entrada[0]["titulo"].casefold()))[0]["titulo"]

    quantidades = contar_por_registro(usuarios, emprestimos, "usuario")
    if any(quantidades):
        usuario, _ = min(zip(usuarios, quantidades), key=lambda entrada: (-entrada[1], entrada[0]["nome"].casefold()))
        usuario_destaque = usuario["nome"]
    return maior, menor, usuario_destaque


def percentual(parte, total):
    """Calcula a porcentagem, usando zero quando não há base de cálculo."""
    return 100 * (parte / total) if total else 0


def analise_estatistica(livros, usuarios, emprestimos):
    """Exibe histórico global, médias dos cadastros atuais e situação do acervo."""
    por_usuario = contar_por_registro(usuarios, emprestimos, "usuario")
    por_livro = contar_por_registro(livros, emprestimos, "livro")
    media_usuario = somar_emprestimos_recursivo(por_usuario) / len(usuarios) if usuarios else 0
    media_livro = somar_emprestimos_recursivo(por_livro) / len(livros) if livros else 0
    total = sum(livro["total"] for livro in livros)
    disponiveis = sum(livro["disponiveis"] for livro in livros)
    maior, menor, usuario = destaques(livros, usuarios, emprestimos)
    if not emprestimos:
        print("Nenhum empréstimo registrado.")
    print(f"Total de empréstimos realizados: {len(emprestimos)}")
    print(f"Média de empréstimos por usuário: {media_usuario:.2f}")
    print(f"Média de empréstimos por livro: {media_livro:.2f}")
    print(f"Livro mais emprestado: {maior}")
    print(f"Livro menos emprestado com movimentação: {menor}")
    print(f"Usuário que mais realizou empréstimos: {usuario}")
    print(f"Percentual de exemplares disponíveis: {percentual(disponiveis, total):.2f}%")
    print(f"Percentual de exemplares emprestados: {percentual(total - disponiveis, total):.2f}%")


def mostrar_soma_recursiva(emprestimos):
    """Agrupa o histórico por ficha de livro e exibe a soma recursiva."""
    quantidades = {}
    for emprestimo in emprestimos:
        identidade = id(emprestimo["livro"])
        quantidades[identidade] = quantidades.get(identidade, 0) + 1
    total = somar_emprestimos_recursivo(list(quantidades.values()))
    print(f"Soma recursiva de empréstimos: {total}")


def relatorio_consolidado(livros, usuarios, emprestimos):
    """Exibe totais, destaques e utilização atual do acervo por exemplar."""
    ativos = sum(1 for emprestimo in emprestimos if emprestimo["ativo"])
    total_exemplares = sum(livro["total"] for livro in livros)
    maior, _, usuario = destaques(livros, usuarios, emprestimos)
    categorias = {}
    for livro in livros:
        categoria = livro["categoria"].casefold()
        if categoria not in categorias:
            categorias[categoria] = [livro["categoria"], 0]
        categorias[categoria][1] += 1

    print(f"Livros cadastrados: {len(livros)}")
    print(f"Usuários cadastrados: {len(usuarios)}")
    print(f"Total de empréstimos realizados: {len(emprestimos)}")
    print(f"Empréstimos ativos: {ativos}")
    print(f"Devoluções realizadas: {len(emprestimos) - ativos}")
    print(f"Livro mais emprestado: {maior}")
    print(f"Usuário que mais utilizou a biblioteca: {usuario}")
    if categorias:
        destaque = min(categorias, key=lambda nome: (-categorias[nome][1], nome))
        print(f"Categoria com mais livros: {categorias[destaque][0]}")
        print("Livros por categoria:")
        for chave in sorted(categorias):
            nome, quantidade = categorias[chave]
            print(f"  {nome}: {quantidade}")
    else:
        print("Nenhuma categoria cadastrada.")
    print(f"Utilização do acervo: {percentual(ativos, total_exemplares):.2f}%")


def main():
    """Mantém os dados em memória e executa o menu principal."""
    livros = []
    usuarios = []
    emprestimos = []

    while True:
        print("BIBLIOPY | MENU PRINCIPAL \n"
        "1 - Cadastrar livro \n"
        "2 - Cadastrar usuário \n"
        "3 - Listar livros \n"
        "4 - Listar usuários \n"
        "5 - Realizar empréstimo \n"
        "6 - Realizar devolução \n"
        "7 - Consultar situação de um livro \n"
        "8 - Consultar resumo da biblioteca \n"
        "9 - Alterar cadastro de livro\n"
        "10 - Alterar cadastro de usuário\n"
        "11 - Excluir livro\n"
        "12 - Excluir usuário\n"
        "13 - Visualizar matriz de movimentação\n"
        "14 - Consultar análise estatística\n"
        "15 - Consultar ranking de livros\n"
        "16 - Realizar busca recursiva\n"
        "17 - Consultar soma recursiva de empréstimos\n"
        "18 - Gerar relatório consolidado\n"
        "0 - Encerrar aplicação")

        opcao = input("Qual das opções você deseja? ")

        match opcao:
            case "1":
                cadastrar_livro(livros)
            case "2":
                cadastrar_usuario(usuarios)
            case "3":
                listar_livros(livros)
                input("\nPressione Enter para voltar ao menu...")
            case "4":
                listar_usuarios(usuarios)
                input("\nPressione Enter para voltar ao menu...")
            case "5":
                realizar_emprestimo(livros, usuarios, emprestimos)
            case "6":
                realizar_devolucao(emprestimos)
            case "7":
                consultar_livro(livros)
            case "8":
                resumo_biblioteca(livros, usuarios, emprestimos)
            case "9":
                alterar_livro(livros)
            case "10":
                alterar_usuario(usuarios)
            case "11":
                excluir_cadastro(livros, emprestimos, "livro", "livro")
            case "12":
                excluir_cadastro(usuarios, emprestimos, "usuario", "usuário")
            case "13":
                mostrar_matriz(usuarios, livros, emprestimos)
            case "14":
                analise_estatistica(livros, usuarios, emprestimos)
            case "15":
                mostrar_ranking(livros, emprestimos)
            case "16":
                consultar_livro(livros, recursiva=True)
            case "17":
                mostrar_soma_recursiva(emprestimos)
            case "18":
                relatorio_consolidado(livros, usuarios, emprestimos)
            case "0":
                print("Fim do programa!")
                break
            case _:
                print("Opção inválida. Escolha de 0 a 18.")


if __name__ == "__main__":
    main()
