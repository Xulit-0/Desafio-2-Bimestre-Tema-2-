livros = []
usuarios = []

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

        case "2":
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

        case "3":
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
        case "4":
            if not usuarios:
                print("Nenhum usuário cadastrado.")
            else:
                for usuario in usuarios:
                    print(f'\nCódigo: {usuario["codigo"]}')
                    print(f'Nome: {usuario["nome"]}')
                    print(f'Tipo: {usuario["tipo"]}')
                    print(f'Curso ou setor: {usuario["curso_setor"]}')
        case "5":
            print("Você escolheu realizar empréstimo")
        case "6":
            print("Você escolheu realizar devolução")
        case "7":
            print("Você escolheu consultar situação de um livro")
        case "8":
            print("Você escolheu consultar resumo da biblioteca")
        case "0":
            print("Fim do programa!")
            break
        case _:
            print("Opção inválida. Escolha de 0 a 8.")
