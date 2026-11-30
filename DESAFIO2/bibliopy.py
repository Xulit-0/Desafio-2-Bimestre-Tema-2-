def cadastrar_livro(livros):
    print("Você escolheu cadastrar livro")
    livro = {
        "codigo": input("Código do livro: ").strip(),
        "titulo": input("Título do livro: ").strip(),
        "autor": input("Nome do autor: ").strip(),
        "categoria": input("Categoria: ").strip(),
    }
    try:
        total = int(input("Quantidade total de exemplares: "))
    except ValueError:
        print("Digite um número inteiro para a quantidade.")
    else:
        if not all(livro.values()):
            print("Preencha todos os campos do livro.")
        elif total <= 0:
            print("A quantidade precisa ser maior que zero.")
        elif any(item["codigo"] == livro["codigo"] for item in livros):
            print("Esse código já está cadastrado.")
        else:
            livro["total"] = total
            livro["disponiveis"] = total
            livros.append(livro)
            print(f'{livro["titulo"]} cadastrado com {total} exemplar(es).')


def cadastrar_usuario(usuarios):
    print("Você escolheu cadastrar usuário")
    usuario = {
        "codigo": input("Código do usuário: ").strip(),
        "nome": input("Nome completo: ").strip(),
        "tipo": input("Tipo (estudante, professor ou funcionário): ").strip().lower(),
        "curso_setor": input("Curso ou setor: ").strip(),
    }

    if not all(usuario.values()):
        print("Preencha todos os campos do usuário.")
    elif any(cadastrado["codigo"] == usuario["codigo"] for cadastrado in usuarios):
        print("Esse código de usuário já está cadastrado.")
    elif usuario["tipo"] not in ["estudante", "professor", "funcionário"]:
        print("Escolha estudante, professor ou funcionário.")
    else:
        usuario["emprestimos"] = 0
        usuarios.append(usuario)
        print(f'{usuario["nome"]} foi cadastrado com sucesso.')


def listar_livros(livros):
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
    if not usuarios:
        print("Nenhum usuário cadastrado.")
    else:
        for usuario in usuarios:
            print(f'\nCódigo: {usuario["codigo"]}')
            print(f'Nome: {usuario["nome"]}')
            print(f'Tipo: {usuario["tipo"]}')
            print(f'Curso ou setor: {usuario["curso_setor"]}')


def buscar_por_codigo(registros, codigo):
    for registro in registros:
        if registro["codigo"] == codigo:
            return registro
    return None


def realizar_emprestimo(livros, usuarios, emprestimos):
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
        "codigo_usuario": usuario["codigo"],
        "codigo_livro": livro["codigo"],
        "dias": dias,
        "ativo": True,
    })
    livro["disponiveis"] -= 1
    usuario["emprestimos"] += 1
    print(f'Empréstimo registrado por {dias} dia(s).')


def realizar_devolucao(livros, emprestimos):
    codigo_usuario = input("Código do usuário: ").strip()
    codigo_livro = input("Código do livro: ").strip()

    for emprestimo in emprestimos:
        if (
            emprestimo["ativo"]
            and emprestimo["codigo_usuario"] == codigo_usuario
            and emprestimo["codigo_livro"] == codigo_livro
        ):
            livro = buscar_por_codigo(livros, codigo_livro)
            livro["disponiveis"] += 1
            emprestimo["ativo"] = False
            print("Devolução registrada.")
            return

    print("Nenhum empréstimo ativo encontrado para esse usuário e livro.")


def consultar_livro(livros):
    livro = buscar_por_codigo(livros, input("Código do livro: ").strip())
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
    "0 - Encerrar aplicação")

    opcao = input("Qual das opções você deseja? ")

    match opcao:
        case "1":
            cadastrar_livro(livros)
        case "2":
            cadastrar_usuario(usuarios)
        case "3":
            listar_livros(livros)
        case "4":
            listar_usuarios(usuarios)
        case "5":
            realizar_emprestimo(livros, usuarios, emprestimos)
        case "6":
            realizar_devolucao(livros, emprestimos)
        case "7":
            consultar_livro(livros)
        case "8":
            resumo_biblioteca(livros, usuarios, emprestimos)
        case "0":
            print("Fim do programa!")
            break
        case _:
            print("Opção inválida. Escolha de 0 a 8.")
