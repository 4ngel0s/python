import random
import math

maxtentativas = 3

def lerint(mensagem, minimo=None, maximo=None):
    tentativas = 0
    while tentativas < maxtentativas :
        entrada = input(mensagem).strip()
        try:
            valor= int(entrada)
            if minimo is not None and valor < minimo:
                print(f"Valor deve ser >= {minimo}.")
                tentativas += 1
                continue
            if maximo is not None and valor > maximo:
                print(f"Valor deve ser <= {maximo}.")
                tentativas += 1
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite o número inteiro")
            tentativas +=1 
        print("Número de tentativas atingido.")
        return None
    
def lerfloat(mensagem, minimo=None, maximo=None):
    tentativas = 0
    while tentativas < maxtentativas:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if minimo is not None and valor < minimo:
                print(f"Valor deve ser >= {minimo}.")
                tentativas += 1
                continue
            if maximo is not None and valor > maximo:
                print(f"Valor deve ser <= {maximo}.")
                tentativas += 1
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número (use ponto ou vírgula).")
            tentativas += 1
    print("Número máximo de tentativas atingido.")
    return None

def limparpontuacao(texto):
    removidos = ". , ; : !? () []{}'"
    resultado = texto
    for ch in removidos:
        resultado = resultado.replace(ch, " ")
    return " ".join(resultado.split())

def exercicio1():
    print("\nExercício 1 - Saudação e análise de nome")
    nomecompleto = input("Digite seu nome completo: ").strip()
    curso = input("Digite seu curso: ").strip()
    nomeformatado = nomecompleto.title()
    vogais = "aeiouáéíóúâêîôûãõ"
    totalvogais = sum(1 for c in nomecompleto.lower() if c in vogais)
    iniciais = "".join(p[0].upper() for p in nomecompleto.split() if p)
    print(f"Olá, {nomeformatado} ({curso})! Bem-vindo(a) à universidade.")
    print(f"Iniciais do nome: {iniciais}")
    print(f"Quantidade de vogais no nome: {totalvogais}")

def exercicio2():
    print("\nExercício 2 - Conversor de temperatura")
    celsius = lerfloat("Digite a temperatura em Celsius: ")
    if celsius is None:
        return
    fahrenheit = celsius * 9 / 5 + 32
    kelvin = celsius + 273.15
    print(f"{celsius:.2f} ℃ = {fahrenheit:.2f} ºF | {kelvin:.2f} K")

def exercicio3():
    print("\nExercício 3 - Média de notas (notasalunos)")
    print("Digite as notas uma a uma. Quando terminar, digite 'fim'.")
    notasalunos = []
    while True:
        entrada = input("Nota (ou 'fim'): ").strip().lower()
        if entrada == "fim":
            break
        try:
            nota = float(entrada.replace(",", "."))
            if nota < 0 or nota > 10:
                print("Nota fora do intervalo 0..10. Tente novamente.")
                continue
            notasalunos.append(nota)
        except ValueError:
            print("Valor inválido. Digite um número ou 'fim'.")
    if not notasalunos:
        print("Nenhuma nota informada.")
        return
    media = sum(notasalunos) / len(notasalunos)
    maior = max(notasalunos)
    menor = min(notasalunos)
    print(f"Quantidade de notas: {len(notasalunos)}")
    print(f"Média: {media:.2f} | Maior: {maior:.2f} | Menor: {menor:.2f}")

def exercicio4():
    print("\nExercício 4 - Validador de senha")
    print("Regras: mínimo 8 caracteres, pelo menos 1 letra e 1 número.")
    tentativa = 0
    while tentativa < maxtentativas:
        senha = input("Digite a senha: ")
        confirmacao = input("Confirme a senha: ")
        if senha != confirmacao:
            print("As senhas não coincidem.")
            tentativa += 1
            continue
        temletra = any(ch.isalpha() for ch in senha)
        temnumero = any(ch.isdigit() for ch in senha)
        if len(senha) >= 8 and temletra and temnumero:
            print("Senha válida e cadastrada com sucesso.")
            return
        else:
            print("Senha inválida. Verifique as regras acima.")
            tentativa += 1
    print("Falha ao cadastrar a senha após várias tentativas.")

def exercicio5():
    print("\nExercício 5 - Ranking de alunos por média")
    qtdalunos = lerint("Quantidade de alunos: ", minimo=1)
    if qtdalunos is None:
        return
    listaalunos = []
    for i in range(qtdalunos):
        nome = input(f"Nome do aluno {i+1}: ").strip()
        media = lerfloat(f"Média do aluno {i+1} (0..10): ", minimo=0, maximo=10)
        if media is None:
            print("Não foi possível registrar a média. Encerrando.")
            return
        listaalunos.append({"nome": nome, "media": media})
    if not listaalunos:
        print("Nenhum aluno cadastrado.")
        return
    mediaturma = sum(a["media"] for a in listaalunos) / len(listaalunos)
    aprovados = [a for a in listaalunos if a["media"] >= 6]
    reprovados = [a for a in listaalunos if a["media"] < 6]
    ranking = sorted(listaalunos, key=lambda a: a["media"], reverse=True)
    print(f"Média da turma: {mediaturma:.2f}")
    print(f"Aprovados: {len(aprovados)} | Reprovados: {len(reprovados)}")
    print("Ranking (do maior para o menor):")
    for posicao, aluno in enumerate(ranking, start=1):
        print(f"{posicao:02d}. {aluno['nome']} - {aluno['media']:.2f}")

def exercicio6():
    print("\nExercício 6 - Análise de texto")
    texto = input("Digite um parágrafo: ").strip().lower()
    texto = limparpontuacao(texto)
    palavras = [p for p in texto.split() if p]
    if not palavras:
        print("Nenhuma palavra válida encontrada.")
        return
    contagem = {}
    for p in palavras:
        contagem[p] = contagem.get(p, 0) + 1
    totalpalavras = len(palavras)
    vocabulario = len(contagem)
    top = sorted(contagem.items(), key=lambda x: x[1], reverse=True)[:3]
    print(f"Total de palavras: {totalpalavras}")
    print(f"Vocabulário (palavras únicas): {vocabulario}")
    print("Top 3 palavras mais frequentes:")
    for termo, freq in top:
        print(f"- {termo}: {freq}")

def exercicio7():
    print("\nExercício 7 - Formação de grupos de estudo")
    nomesentrada = input("Digite os nomes separados por vírgula: ").strip()
    if not nomesentrada:
        print("Lista de nomes vazia.")
        return
    listanomes = [n.strip() for n in nomesentrada.split(",") if n.strip()]
    if not listanomes:
        print("Nenhum nome válido encontrado.")
        return
    tamanhogrupo = lerint("Tamanho de cada grupo (>=1): ", minimo=1)
    if tamanhogrupo is None:
        return
    random.shuffle(listanomes)
    grupos = [listanomes[i:i + tamanhogrupo] for i in range(0, len(listanomes), tamanhogrupo)]
    print("Grupos formados:")
    for indice, grupo in enumerate(grupos, start=1):
        print(f"Grupo {indice}: {', '.join(grupo)}")

def exercicio8():
    print("\nExercício 8 - Classe Aluno com média e aprovação")

    class Aluno:
        def __init__(self, nome, notasalunos):
            self.nome = nome
            self.notasalunos = notasalunos

        def media(self):
            if not self.notasalunos:
                return 0.0
            return sum(self.notasalunos) / len(self.notasalunos)

        def aprovado(self):
            return self.media() >= 6.0

    qtdalunos = lerint("Quantos alunos deseja cadastrar? ", minimo=1)
    if qtdalunos is None:
        return

    listaobjetos = []
    for i in range(qtdalunos):
        nome = input(f"Nome do aluno {i+1}: ").strip()
        notasalunos = []
        print("Digite as notas do aluno (0..10). Digite 'fim' para encerrar.")
        while True:
            entrada = input("Nota (ou 'fim'): ").strip().lower()
            if entrada == "fim":
                break
            try:
                nota = float(entrada.replace(",", "."))
                if 0 <= nota <= 10:
                    notasalunos.append(nota)
                else:
                    print("Nota fora do intervalo 0..10.")
            except ValueError:
                print("Valor inválido. Digite um número ou 'fim'.")
        aluno = Aluno(nome, notasalunos)
        listaobjetos.append(aluno)

    if not listaobjetos:
        print("Nenhum aluno cadastrado.")
        return

    mediaturma = sum(a.media() for a in listaobjetos) / len(listaobjetos)
    melhoraluno = max(listaobjetos, key=lambda a: a.media())
    pioresaluno = min(listaobjetos, key=lambda a: a.media())
    aprovados = [a for a in listaobjetos if a.aprovado()]
    reprovados = [a for a in listaobjetos if not a.aprovado()]

    print(f"Média da turma: {mediaturma:.2f}")
    print(f"Melhor aluno: {melhoraluno.nome} ({melhoraluno.media():.2f})")
    print(f"Pior aluno: {pioresaluno.nome} ({pioresaluno.media():.2f})")
    print(f"Aprovados: {len(aprovados)} | Reprovados: {len(reprovados)}")

def menu():
    opcoes = {
        "1": ("Saudação e análise de nome", exercicio1),
        "2": ("Conversor de temperatura", exercicio2),
        "3": ("Média de notas (notasalunos)", exercicio3),
        "4": ("Validador de senha", exercicio4),
        "5": ("Ranking de alunos por média", exercicio5),
        "6": ("Análise de texto", exercicio6),
        "7": ("Formação de grupos", exercicio7),
        "8": ("POO: Classe Aluno", exercicio8),
        "0": ("Sair", None),
    }

    while True:
        print("\n" + "=" * 60)
        print("MENU - Exercícios (1 a 8) | 0 para sair")
        for chave in sorted(k for k in opcoes.keys() if k != "0"):
            print(f" {chave} - {opcoes[chave][0]}")
        print("0 - Sair")
        print("=" * 60)

        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Encerrando. Até mais!")
            break
        if escolha in opcoes and opcoes[escolha][1] is not None:
            print("\n" + "=" * 60)
            print(f"Executando: {opcoes[escolha][0]}")
            print("=" * 60)
            try:
                opcoes[escolha][1]()
            except Exception as e:
                print(f"Ocorreu um erro inesperado: {e}")
            print("=" * 60)
        else:
            print("Opção inválida. Tente novamente.")

