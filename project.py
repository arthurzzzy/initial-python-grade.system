# Sistema de Gestão de Notas de Alunos

# Função para cadastrar notas
def cadastrar_notas():
    notas = []  # Lista para armazenar as notas
    while True:
        try:
            nota = float(input("Digite uma nota (ou -1 para encerrar): "))
            if nota == -1:
                break
            if 0 <= nota <= 10:
                notas.append(nota)
            else:
                print("Nota inválida. Digite um valor entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")
    return notas

# Função para calcular a média das notas
def calcular_media(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

# Função para determinar a situação do aluno
def determinar_situacao(media):
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"

# Função para exibir o relatório final
def exibir_relatorio(notas, media, situacao):
    print("\n--- RELATÓRIO FINAL ---")
    print("Notas do aluno:", notas)
    print(f"Média: {media:.2f}")
    print("Situação:", situacao)

# Programa principal
def main():
    print("=== Sistema de Gestão de Notas ===")
    notas = cadastrar_notas()
    media = calcular_media(notas)
    situacao = determinar_situacao(media)
    exibir_relatorio(notas, media, situacao)

# Executar o programa
main()