### Versão 1.0
# Criar funções com as regras:
    # Deposito: positional only
    # Saque: keyword only
    # Extrato: keyword only and positional only

### Versão 1.1
# Criar funções para criação de usuário e conta:
    # Usuário deve conter:
        # Nome;
        # Data nascimento;
        # CPF - Somente números pois não pode haver dois iguais;
        # endereço - Formato: logradouro, num - bairro - cidade/sigla estado
    # Conta deve conter:
        # Agência - fixo: 0001;
        # Número da conta - sequencial iniciando em 1;
        # usuário - Pode ter mais de uma conta, mas a conta pode ter só um usuário

### Versão 1.2
# Criar funções para criação de usuário e conta:
    # Listar usuários;
    # Lista conta.



menu = """

[u] Criar Usuário
[l] Listar Usuário
[c] Criar Conta
[a] Listar Contas
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 1500
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
usuarios = []
contas = []
nome_lista = []

def criar_usuario():
    nome = input('Entre com o nome do usuário: ' )

    nascimento = input('Digite a data de nascimento: ')

    cpf = (input('Digite somente os números do CPF: '))
    while len(cpf) != 11:
        cpf = input('CPF inválido! Digite um CPF válido: ')
    for pessoa in usuarios:
        if cpf == pessoa['cpf'] or len(cpf) != 11:
            while cpf == pessoa['cpf'] or len(cpf) != 11:
                if cpf == pessoa['cpf']:
                    cpf = input('CPF já existente! Digite um CPF ainda não inserido: ')
                if len(cpf) != 11:
                    cpf = input('CPF inválido! Digite um CPF válido: ')

    print('Endereço:')
    rua = input('   Rua: ')
    num = int(input('   Número: '))
    bairro = input('    Bairro: ')
    cidade = input('    Cidade: ')
    estado = input('    Estado(UF): ')

    pessoa = {
        'nome': nome,
        'data_nascimento': nascimento,
        'cpf': cpf,
        'endereco': f'{rua}, {num} - {bairro} - {cidade}/{estado}'
    }

    print(f'\nUsuário {pessoa["nome"]} cadastrado com sucesso!\n')

    return pessoa


def listar_usuario():
    cont = 1
    print("\n================ USUÁRIOS ================")
    for pessoa in usuarios:
        print(f"""
Usuário 0{cont}:
    Nome: {pessoa['nome']}
    Data: {pessoa['data_nascimento']}
    CPF: {pessoa['cpf']}
    Endereço: {pessoa['endereco']}""")
        cont += 1
    print("\n==========================================")


def criar_conta(usuarios):
    agencia = '0001'

    numero_conta = input('Entre com número da conta: ')
    if numero_conta[0] != '1':
        while numero_conta[0] != '1':
            numero_conta = input('O número da conta deve iniciar com o dígito 1! Entre com número de conta válido: ')
    for conta in contas:
        if numero_conta == conta['numero_conta']:
            while numero_conta == conta['numero_conta'] or numero_conta[0] != '1':
                if numero_conta == conta['numero_conta']:
                    numero_conta = input('Número de conta já existente! Entre com número de conta novo: ')
                if numero_conta[0] != '1':
                    numero_conta = input('O número da conta deve iniciar com o dígito 1! Entre com número de conta válido: ')

    usuario_conta = input('Entre com o nome do usuário: ')
    for pessoa in usuarios:
        nome_lista.append(pessoa['nome'])
    if not usuario_conta in nome_lista:
        while not usuario_conta in nome_lista:
            usuario_conta = input('Usuário não cadastrado! Entre com um usuário já existente: ')

    conta = {
        'agencia': agencia,
        'numero_conta': numero_conta ,
        'usuario': usuario_conta
    }

    print(f'Conta: {agencia} - Número: {numero_conta}\nCadastrada com sucesso!')

    return conta


def listar_conta():
    cont = 1
    print("\n================ CONTAS ================")
    for conta in contas:
        print(f"""
Conta 0{cont}:
    Nome: {conta['usuario']}
    Agência: {conta['agencia']}
    Número: {conta['numero_conta']}
    """)
        cont += 1
    print("\n==========================================")


def deposito(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato

def extrato_bancario(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato, numero_saques


while True:

    opcao = input(menu)

    if opcao == 'u':
        usuarios.append(criar_usuario())

    if opcao == 'l':
        listar_usuario()

    if opcao == 'c':
        contas.append(criar_conta(usuarios))

    if opcao == 'a':
        listar_conta()

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = deposito(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = saque(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=limite,
            numero_saques=numero_saques,
            limite_saques=LIMITE_SAQUES
        )

    elif opcao == "e":
        extrato_bancario(saldo, extrato=extrato)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
