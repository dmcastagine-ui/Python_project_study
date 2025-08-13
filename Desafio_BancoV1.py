menu = """
====== Menu ======
[1] Depositar
[2] sacar
[3] extrato
[4] sair
==================
"""

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3


while True:
    opção = input(menu)

    if opção == ("1"):
       print("===== Deposito =====")
       deposito = float(input('Informe o valor de Deposito: '))

       if deposito > 0: #varificar se o valor deposito não é negativo e evitar problemas
          saldo += deposito
          extrato += f"Deposito: R$ {deposito:.2f}\n"

       else:
           print("Operação Falhou! O Valor informado é inválido")

    #Processo de saque e verificações

    elif opção == ("2"):
        print("===== Sacar =====")
        valor_sacar = float(input('Informe o valor de para Sacar: '))

        excedeu_saldo = valor_sacar > saldo

        excedeu_limite = valor_sacar > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES
        
        if excedeu_saldo:
            print("Operação Falhou! Você não tem Saldo suficiente")
            
        elif excedeu_limite:
            print("Operação Falhou! O valor do saque excedeu o limite")
        
        elif excedeu_saques:
            print("Operação Falhou! Número máximo de saques excedido!")

        elif valor_sacar > 0:
            saldo -= valor_sacar
            extrato += f"Saque: R$ {valor_sacar:.2f}\n"
            numero_saques += 1
        
        else:
            print("Operação Falhou! O Valor informado é inválido")
            
    
    elif opção == ("3"):
        print("===== Extrato =====")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\n Saldo: R$ {saldo:.2f}")


    elif opção == ("4"):
        print("===== sair =====")
        print("Obrigado por acessar nosso Banco!")
        print("================")
        break

    else:
        print ("Operação Inválida, por favor selecione novamente a operação.")  
