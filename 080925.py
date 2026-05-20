from typing import List, Dict

def lerinteiro(prompt: str, minimo: int | None = None, maximo: int | None = None) -> int:
    while True:
        try:
            s = input(prompt).strip()
            valor=int(s)
            if minimo is not None and valor < minimo:
                print(f"Valor deve ser >= {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Valor deve ser <= {maximo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

def lerreal(prompt: str, minimo: float|None= None, maximo: float|None= None) -> float:
    while True:
        try:
            s = input(prompt).strip().replace(",", ".")
            valor=float(s)
            if minimo is not None and valor < minimo:
                print(f"Valor deve ser >= {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Valor deve ser <= {maximo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número (use virgula ou ponto para decimais).")

def formatarmoeda(valor: float) -> str:
    return f"R$ {valor:.2f}"
#exercicio 1: cadastro simples e calculo de idade
def ex1_cadastro_idade() -> None:
    print("\n[Ex1] Cadastro simples e cálculo de idade")
    nome= input("Seu nome: ").strip()
    ano= lerinteiro("Ano de nascimento (ex.: 1990): ", minimo=1900, maximo=2100)
    ano_atual= lerinteiro("Ano atual (ex.:2025): ", minimo=1900, maximo=2100)
    idade= ano_atual - ano
    print(f"{nome}, sua idade aproximada é {idade} anos.\n")
#exercicio 2: media de notas de alunos (usa notasalunos)
def ex2_media_notasalunos() -> None:
    print("\n[Ex2] Cálculo de média de notas de alunos")
    qtd=lerinteiro("Quantos alunos deseja lançar?", minimo=1, maximo=1000)
    notasalunos: List[float] =[]
    for i in range(1, qtd+1):
        nota=lerreal(f"Nota do aluno {i} (0 a 10): ", minimo=0, maximo=10)
        notasalunos.append(nota)
    media=sum(notasalunos) / len(notasalunos)
    print(f"Média da turma: {media:.2f}")
    if media >= 7:
        print("Situação da turma: Boa (>=7).")
    elif media >= 5:
        print("Situação da turma: Regular (>=5 e < 7).")
    else:
        print("Situação da turma: PRECISA MELHORAR (< 5).")
    print()
#exercicio 3: caixa simple com desconto
def ex3_caixa_desconto() -> None:
    print("\n[Ex3] Caixa simples com desconto")
    print("Informe os preços dos produtos. Digite 0 para finalizar.")
    total = 0.0
    while True:
        preco= lerreal("Preço do produto (ou 0 para encerrar): R$ ", minimo=0)
        if preco == 0:
            break
        total += preco
    # Exercício 2: Média de notas de alunos (usa notasalunos)
def ex2_media_notasalunos() -> None:
    print("\n[Ex2] Cálculo de média de notas de alunos")
    qtd = lerinteiro("Quantos alunos deseja lançar? ", minimo=1, maximo=1000)
    notasalunos: List[float] = []
    for i in range(1, qtd + 1):
        nota = lerreal(f"Nota do aluno {i} (0 a 10): ", minimo=0, maximo=10)
        notasalunos.append(nota)
    media = sum(notasalunos) / len(notasalunos)
    print(f"Média da turma: {media: .2f}")
    if media >= 7:
        print("Situação da turma: BOA (>= 7).")
    elif media >= 5:
        print("Situação da turma: REGULAR (>= 5 e < 7).")
    else:
        print("Situação da turma: PRECISA MELHORAR (< 5).")
    print()

# Exercício 3: Caixa simples com desconto
def ex3_caixa_desconto() -> None:
    print("\n[Ex3] Caixa simples com desconto")
    print("Informe os preços dos produtos. Digite 0 para finalizar.")
    total = 0.0
    while True:
        preco = lerreal("Preço do produto (ou 0 para encerrar): R$ ", minimo=0)
        if preco == 0:
            break
        total += preco
    print(f"Subtotal: {formatarmoeda(total)}")
    desc_percent = lerreal("Desconto (%): ", minimo=0, maximo=100)
    desconto = total * (desc_percent / 100.0)
    total_final = total - desconto
    print(f"Desconto: {formatarmoeda(desconto)}")
    print(f"Total a pagar: {formatarmoeda(total_final)}\n")

# Exercício 4: Analisador de texto
def ex4_analisador_texto() -> None:
    print("\n[Ex4] Analisador de texto")
    texto = input("Digite um texto: ").strip()
    palavras = [p for p in texto.replace("\n", " ").split(" ") if p != ""]
    qtd_palavras = len(palavras)
    qtd_chars = len(texto)
    vogais = sum(1 for c in texto.lower() if c in "aeiouacióúâêîôûãõ")
    print(f"Palavras: {qtd_palavras}")
    print(f"Caracteres (inclui espaços): {qtd_chars}")
    print(f"Vogais (aprox.): {vogais}\n")

# Exercício 5: Validador de senha (força básica)
def ex5_validador_senha() -> None:
    print("\n[Ex5] Validador de força de senha (básico)")
    senha = input("Digite uma senha: ")
    tamanho = len(senha) >= 8
    maiuscula = any(c.isupper() for c in senha)
    minuscula = any(c.islower() for c in senha)
    digito = any(c.isdigit() for c in senha)
    especial = any(c in "!@#$%^&*()-_=+[]{};:,.?/" for c in senha)
    pontos = sum([tamanho, maiuscula, minuscula, digito, especial])
    if pontos <= 2:
        nivel = "FRACA"
    elif pontos == 3 or pontos == 4:
        nivel = "MÉDIA"
    else:
        nivel = "FORTE"
    print(f"Força da senha: {nivel} (critérios atendidos: {pontos}/5)\n")

# Exercício 6: Conversor de unidades (temperatura e distância)
def ex6_conversor_unidades() -> None:
    print("\n[Ex6] Conversor de unidades")
    print("1) Celsius -> Fahrenheit")
    print("2) Fahrenheit -> Celsius")
    print("3) Km -> Milhas")
    print("4) Milhas -> Km")
    opc = lerinteiro("Escolha: ", minimo=1, maximo=4)
    if opc == 1:
        c = lerreal("Celsius: ")
        f = c * 9 / 5 + 32
        print(f"{c:.2f} ℃ = {f:.2f} ºF\n")
    elif opc == 2:
        f = lerreal("Fahrenheit: ")
        c = (f - 32) * 5 / 9
        print(f"{f:.2f} ºF = {c:.2f} ºC\n")
    elif opc == 3:
        km = lerreal("Quilômetros: ")
        mi = km / 1.60934
        print(f"{km:.2f} km = {mi:.2f} milhas\n")
    else:
        mi = lerreal("Milhas: ")
        km = mi * 1.60934
        print(f"{mi:.2f} milhas = {km:.2f} km\n")

# Exercício 7: Gerenciador de tarefas simples
def ex7_gerenciador_tarefas() -> None:
    print("\n[Ex7] Gerenciador de tarefas")
    listatarefas: List[str] = []
    while True:
        print("\nMenu Tarefas:")
        print("1) Adicionar tarefa")
        print("2) Listar tarefas")
        print("3) Concluir (remover) tarefa")
        print("4) Sair do gerenciador")
        op = lerinteiro("Escolha: ", minimo=1, maximo=4)
        if op == 1:
            t = input("Descrição da tarefa: ").strip()
            if t != "":
                listatarefas.append(t)
                print("Tarefa adicionada.")
            else:
                print("Descrição vazia, tente novamente.")
        elif op == 2:
            if not listatarefas:
                print("Nenhuma tarefa.")
            else:
                print("Tarefas:")
                for i, t in enumerate(listatarefas, start=1):
                    print(f"{i}. {t}")
        elif op == 3:
            if not listatarefas:
                print("Nenhuma tarefa para remover.")
            else:
                idx = lerinteiro("Número da tarefa a concluir: ", minimo=1, maximo=len(listatarefas))
                removida = listatarefas.pop(idx - 1)
                print(f"Tarefa concluída: {removida}")
        else:
            print("Saindo do gerenciador de tarefas.")
            break

# Exercício 8: Arquivos - salvar e Ler relatório
def ex8_relatorio_arquivo() -> None:
    print("\n[Ex8] Gerar e ler relatório simples em arquivo texto")
    titulo = input("Título do relatório: ").strip()
    conteudo = input("Conteúdo (linha única): ").strip()
    caminho = input("Caminho do arquivo para salvar (ex.: relatorio.txt): ").strip()
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(titulo + "\n")
            f.write("-" * max(10, len(titulo)) + "\n")
            f.write(conteudo + "\n")
        print(f"Relatório salvo em: {caminho}")
        print("\nLendo o arquivo salvo:")
        with open(caminho, "r", encoding="utf-8") as f:
            print(f.read())
    except OSError as e:
        print(f"Erro ao acessar o arquivo: {e}")
    print()
# Menu principal
def menu() -> None:
    while True:
        print("\n=== LISTA DE EXERCÍCIOS (CLI) ===")
        print("1) Cadastro e idade")
        print("2) Média de notasalunos")
        print("3) Caixa com desconto")
        print("4) Analisador de texto")
        print("5) Validador de senha")
        print("6) Conversor de unidades")
        print("7) Gerenciador de tarefas")
        print("8) Arquivo: relatório simples")
        print("9) Sair")
        opc = lerinteiro("Escolha: ", minimo=1, maximo=9)
        if opc == 1:
            ex1_cadastro_idade()
        elif opc == 2:
            ex2_media_notasalunos()
        elif opc == 3:
            ex3_caixa_desconto()
        elif opc == 4:
            ex4_analisador_texto()
        elif opc == 5:
            ex5_validador_senha()
        elif opc == 6:
            ex6_conversor_unidades()
        elif opc == 7:
            ex7_gerenciador_tarefas()
        elif opc == 8:
            ex8_relatorio_arquivo()
        else:
            print("Encerrando. Até mais!")
            break

# Execução principal
if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\nExecução interrompida pelo usuário.")