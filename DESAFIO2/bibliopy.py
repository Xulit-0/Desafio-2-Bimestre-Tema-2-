LIMITE_TENTATIVAS = 3


class LimiteDeTentativas(Exception):
    """Sinaliza ao menu que a operação deve ser cancelada."""


def ler_texto_obrigatorio(pergunta, validar=None, aviso=""):
    """Repete a leitura até preencher o campo e passar pela validação opcional."""
    tentativas = 0
    while tentativas < LIMITE_TENTATIVAS:
        tentativas += 1
        texto = input(pergunta).strip()
        if not texto:
            print("Campo obrigatório. Preencha o campo e tente novamente.")
        elif validar is not None and not validar(texto):
            print(aviso)
        else:
            return texto

    raise LimiteDeTentativas


def ler_nome_usuario(pergunta):
    """Lê um nome preenchido e sem caracteres numéricos."""
    return ler_texto_obrigatorio(
        pergunta,
        lambda nome: not any(caractere.isnumeric() for caractere in nome),
        "Nome inválido: o nome completo não pode conter números. Tente novamente.",
    )


def ler_tipo_usuario(pergunta):
    """Lê um dos três tipos permitidos, aceitando maiúsculas."""
    return ler_texto_obrigatorio(
        pergunta,
        lambda tipo: tipo.lower() in TIPOS_USUARIO,
        "Tipo inválido: digite estudante, professor ou funcionário. Tente novamente.",
    ).lower()


def ler_codigo_novo(registros, rotulo):
    """Repete a leitura até receber um código numérico ainda disponível."""
    tentativas = 0
    while tentativas < LIMITE_TENTATIVAS:
        tentativas += 1
        codigo = input(f"Código do {rotulo}: ").strip()
        if not codigo.isascii() or not codigo.isdecimal():
            print("Código inválido: digite apenas algarismos de 0 a 9. Tente novamente.")
        elif buscar_por_codigo(registros, codigo) is not None:
            print(f"Dados inválidos: o código {codigo} já está cadastrado. Use um código diferente e tente novamente.")
        else:
            return codigo

    raise LimiteDeTentativas


def ler_total_exemplares(pergunta, minimo=1):
    """Repete a pergunta até receber um inteiro igual ou superior ao mínimo."""
    tentativas = 0
    while tentativas < LIMITE_TENTATIVAS:
        tentativas += 1
        try:
            total = int(input(pergunta))
        except ValueError:
            print("Digite um número inteiro para a quantidade. Tente novamente.")
            continue

        if total >= minimo:
            return total
        if minimo == 1:
            print("A quantidade precisa ser maior que zero. Tente novamente.")
        else:
            print(f"Já há {minimo} exemplares emprestados. Digite {minimo} ou mais.")

    raise LimiteDeTentativas


def cadastrar_livro(livros):
    """Lê, valida e acrescenta um livro ao catálogo."""
    print("Você escolheu cadastrar livro")
    codigo = ler_codigo_novo(livros, "livro")

    livro = {
        "codigo": codigo,
        "titulo": ler_texto_obrigatorio("Título do livro: "),
        "autor": ler_texto_obrigatorio("Nome do autor: "),
        "categoria": ler_texto_obrigatorio("Categoria: "),
    }
    total = ler_total_exemplares("Quantidade total de exemplares: ")
    livro["total"] = total
    livro["disponiveis"] = total
    livros.append(livro)
    print(f'{livro["titulo"]} cadastrado com {total} exemplar(es).')


def cadastrar_usuario(usuarios):
    """Lê, valida e acrescenta um usuário à lista."""
    print("Você escolheu cadastrar usuário")
    codigo = ler_codigo_novo(usuarios, "usuário")

    usuario = {
        "codigo": codigo,
        "nome": ler_nome_usuario("Nome completo: "),
        "tipo": ler_tipo_usuario("Tipo (estudante, professor ou funcionário): "),
        "curso_setor": ler_texto_obrigatorio("Curso ou setor: "),
    }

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


def ler_cadastro_existente(registros, rotulo, bloqueado=None, aviso="", *, buscar=buscar_por_codigo):
    """Procura um cadastro elegível em até três tentativas."""
    tentativas = 0
    while tentativas < LIMITE_TENTATIVAS:
        tentativas += 1
        codigo = input(f"Código do {rotulo}: ").strip()
        registro = buscar(registros, codigo)
        if registro is None:
            print(f"Código de {rotulo} inválido ou não cadastrado. Tente novamente.")
        elif bloqueado is not None and bloqueado(registro):
            print(aviso)
        else:
            return registro
    raise LimiteDeTentativas


def realizar_emprestimo(livros, usuarios, emprestimos):
    """Registra a movimentação e devolve um aviso para o menu."""
    usuario = ler_cadastro_existente(usuarios, "usuário")
    livro = ler_cadastro_existente(livros, "livro")
    if livro["disponiveis"] == 0:
        return "Livro em falta: nenhum exemplar disponível para empréstimo."

    dias = ler_total_exemplares("Quantidade de dias do empréstimo: ")

    emprestimos.append({
        "usuario": usuario,
        "livro": livro,
        "dias": dias,
        "ativo": True,
    })
    livro["disponiveis"] -= 1
    usuario["emprestimos"] += 1
    return f"Empréstimo registrado por {dias} dia(s)."


def realizar_devolucao(usuarios, emprestimos):
    """Encerra o empréstimo ativo mais antigo do usuário para o livro informado."""
    usuario = ler_cadastro_existente(usuarios, "usuário")
    tentativas = 0
    while tentativas < LIMITE_TENTATIVAS:
        tentativas += 1
        codigo_livro = input("Código do livro: ").strip()
        for emprestimo in emprestimos:
            livro = emprestimo["livro"]
            if (
                emprestimo["ativo"]
                and emprestimo["usuario"] is usuario
                and livro["codigo"] == codigo_livro
            ):
                livro["disponiveis"] += 1
                emprestimo["ativo"] = False
                return "Devolução registrada. Um exemplar voltou a ficar disponível."

        print("Nenhum empréstimo ativo encontrado para esse usuário e livro. Tente outro código de livro.")
    raise LimiteDeTentativas


def consultar_livro(livros, recursiva=False):
    """Exibe a ficha e a disponibilidade usando a busca escolhida."""
    buscar = buscar_livro_recursivo if recursiva else buscar_por_codigo
    livro = ler_cadastro_existente(livros, "livro", buscar=buscar)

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

    print("\nRESUMO GERAL DA BIBLIOTECA")
    print(f'Livros cadastrados: {len(livros)}')
    print(f'Usuários cadastrados: {len(usuarios)}')
    print(f'Empréstimos ativos: {ativos}')
    print(f'Total de exemplares disponíveis: {disponiveis}')
    print(f'Total de exemplares emprestados: {emprestados}')


TIPOS_USUARIO = ("estudante", "professor", "funcionário")


def alterar_livro(livros):
    """Atualiza os dados do livro, preservando seu código e os empréstimos ativos."""
    livro = ler_cadastro_existente(livros, "livro")

    titulo = ler_texto_obrigatorio("Novo título: ")
    autor = ler_texto_obrigatorio("Novo autor: ")
    categoria = ler_texto_obrigatorio("Nova categoria: ")
    emprestados = livro["total"] - livro["disponiveis"]
    total = ler_total_exemplares("Nova quantidade total: ", max(1, emprestados))
    livro.update(titulo=titulo, autor=autor, categoria=categoria,
                 total=total, disponiveis=total - emprestados)
    print("Livro alterado.")


def alterar_usuario(usuarios):
    """Atualiza nome, tipo e vínculo, preservando código e contador."""
    usuario = ler_cadastro_existente(usuarios, "usuário")

    nome = ler_nome_usuario("Novo nome: ")
    tipo = ler_tipo_usuario("Novo tipo (estudante, professor ou funcionário): ")
    curso_setor = ler_texto_obrigatorio("Novo curso ou setor: ")
    usuario.update(nome=nome, tipo=tipo, curso_setor=curso_setor)
    print("Usuário alterado.")


def excluir_cadastro(registros, emprestimos, campo, rotulo):
    """Remove um cadastro após confirmação, se não houver empréstimo ativo."""
    registro = ler_cadastro_existente(
        registros,
        rotulo,
        lambda cadastro: any(e["ativo"] and e[campo] is cadastro for e in emprestimos),
        f"Não é possível excluir {rotulo} com empréstimo ativo. Tente outro código.",
    )
    resposta = ler_texto_obrigatorio(
        "Confirma a exclusão? (s/n): ",
        lambda valor: valor.lower() in ("s", "n"),
        "Resposta inválida. Digite s para confirmar ou n para cancelar.",
    )
    if resposta.lower() == "n":
        return "Exclusão cancelada."
    registros.remove(registro)
    return f"Cadastro de {rotulo} excluído."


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

    print("\nMATRIZ DE MOVIMENTAÇÃO")
    print("Linhas: códigos dos usuários. Colunas: códigos dos livros.")
    print("Cada célula conta empréstimos realizados, incluindo os devolvidos.")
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
    print("\nRANKING DE LIVROS MAIS EMPRESTADOS")
    print("Posição | Código | Título | Autor | Empréstimos realizados")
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
    print("\nANÁLISE ESTATÍSTICA DA BIBLIOTECA")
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

    print("\nRELATÓRIO CONSOLIDADO DA BIBLIOTECA")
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
    aviso_menu = ""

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

        if aviso_menu:
            print(aviso_menu)
            aviso_menu = ""

        opcao = input("Qual das opções você deseja? ")

        try:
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
                    aviso_menu = realizar_emprestimo(livros, usuarios, emprestimos)
                case "6":
                    aviso_menu = realizar_devolucao(usuarios, emprestimos)
                case "7":
                    consultar_livro(livros)
                    input("\nPressione Enter para voltar ao menu...")
                case "8":
                    resumo_biblioteca(livros, usuarios, emprestimos)
                    input("\nPressione Enter para voltar ao menu...")
                case "9":
                    alterar_livro(livros)
                case "10":
                    alterar_usuario(usuarios)
                case "11":
                    aviso_menu = excluir_cadastro(livros, emprestimos, "livro", "livro")
                case "12":
                    aviso_menu = excluir_cadastro(usuarios, emprestimos, "usuario", "usuário")
                case "13":
                    mostrar_matriz(usuarios, livros, emprestimos)
                    input("\nPressione Enter para voltar ao menu...")
                case "14":
                    analise_estatistica(livros, usuarios, emprestimos)
                    input("\nPressione Enter para voltar ao menu...")
                case "15":
                    mostrar_ranking(livros, emprestimos)
                    input("\nPressione Enter para voltar ao menu...")
                case "16":
                    consultar_livro(livros, recursiva=True)
                    input("\nPressione Enter para voltar ao menu...")
                case "17":
                    mostrar_soma_recursiva(emprestimos)
                    input("\nPressione Enter para voltar ao menu...")
                case "18":
                    relatorio_consolidado(livros, usuarios, emprestimos)
                    input("\nPressione Enter para voltar ao menu...")
                case "0":
                    print("Fim do programa!")
                    break
                case _:
                    print("Opção inválida. Escolha de 0 a 18.")
        except LimiteDeTentativas:
            aviso_menu = "Erro: três tentativas inválidas. Operação cancelada. Você voltou ao menu principal."


if __name__ == "__main__":
    main()
