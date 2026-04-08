# Jogo de Adivinhação (Primeira versão do Jogo da Forca)
# Desenvolvido para RISC-V (RARS)
# Descrição: O computador escolhe um número de 1 a 10 e o usuário tenta adivinhar.
# Digite 0 para sair.

.data
    msg_boas_vindas: .asciz "\n--- Bem-vindo ao Jogo de Adivinhação! ---\n"
    msg_instrucao:   .asciz "Tente adivinhar o número entre 1 e 10 (ou 0 para sair): "
    msg_acertou:     .asciz "Parabéns! Você acertou!\n"
    msg_errou:       .asciz "Errado! Tente novamente.\n"
    msg_saiu:        .asciz "Saindo do jogo... Até logo!\n"
    msg_nl:          .asciz "\n"

.text
.globl main

main:
    # Exibe mensagem de boas-vindas
    la a0, msg_boas_vindas
    li a7, 4
    ecall

loop_principal:
    # Gera um novo número aleatório entre 1 e 10
    jal ra, gerar_numero
    mv s0, a0          # Salva o número secreto em s0

jogo_loop:
    # Solicita entrada do usuário
    la a0, msg_instrucao
    li a7, 4
    ecall

    jal ra, ler_entrada
    mv s1, a0          # Salva a tentativa em s1

    # Verifica se o usuário quer sair (0)
    beq s1, zero, fim_jogo

    # Verifica a tentativa
    mv a0, s1          # Tentativa
    mv a1, s0          # Número secreto
    jal ra, processar_tentativa

    # Se a0 retornar 1, o usuário acertou
    li t0, 1
    beq a0, t0, loop_principal  # Se acertou, gera outro número

    j jogo_loop        # Se errou, tenta o mesmo número de novo

fim_jogo:
    la a0, msg_saiu
    li a7, 4
    ecall

    li a7, 10          # Syscall para sair
    ecall

# --- Funções ---

# gerar_numero: Gera um número aleatório entre 1 e 10
# Retorno: a0 = número gerado
gerar_numero:
    # RARS syscall 42: a1 = limite superior (exclusivo)
    # Para 1-10, geramos 0-9 e somamos 1
    li a0, 0           # ID do gerador
    li a1, 10          # Limite (0 a 9)
    li a7, 42
    ecall
    addi a0, a0, 1     # Ajusta para 1-10
    ret

# ler_entrada: Lê um inteiro do console
# Retorno: a0 = inteiro lido
ler_entrada:
    li a7, 5
    ecall
    ret

# processar_tentativa: Compara a tentativa com o número secreto
# Argumentos: a0 = tentativa, a1 = secreto
# Retorno: a0 = 1 se igual, 0 se diferente
processar_tentativa:
    beq a0, a1, acertou

    # Errou
    la a0, msg_errou
    li a7, 4
    ecall
    li a0, 0
    ret

acertou:
    la a0, msg_acertou
    li a7, 4
    ecall
    li a0, 1
    ret
