class BankAccount:
    def __init__(self, titular, saldo_inicial=0):
        self.__titular = titular          # Atributo privado para o titular da conta
        self.__saldo = saldo_inicial      # Atributo privado para o saldo
        self.__historico = []             # Lista para armazenar o histórico de transações

    @property
    def saldo(self):
      #Propriedade para ler o saldo (somente leitura)
        return self.__saldo

    @property
    def titular(self):
        #Propriedade para ler o titular (somente leitura)
        return self.__titular

    def depositar(self, valor):
       #Método para realizar depósitos
        if valor <= 0:
            return "O valor do depósito deve ser positivo."
        
        self.__saldo += valor
        # Registra a transação no histórico
        self.__historico.append(f"Depósito: +R${valor:.2f} | Saldo: R${self.__saldo:.2f}")
        return f"Depósito de R${valor:.2f} realizado com sucesso."

    def sacar(self, valor):
        #Método para realizar saques
        if valor <= 0:
            return "O valor do saque deve ser positivo."
        if valor > self.__saldo:
            return "Saldo insuficiente para o saque."
        
        self.__saldo -= valor
        # Registra a transação no histórico
        self.__historico.append(f"Saque: -R${valor:.2f} | Saldo: R${self.__saldo:.2f}")
        return f"Saque de R${valor:.2f} realizado com sucesso."

    def transferir(self, valor, conta_destino):
        #Método para transferir para outra conta
        if valor <= 0:
            return "O valor da transferência deve ser positivo."
        if valor > self.__saldo:
            return "Saldo insuficiente para a transferência."
        if not isinstance(conta_destino, BankAccount):
            return "Conta de destino inválida."
        
        # Realiza a transferência
        self.__saldo -= valor
        conta_destino.__saldo += valor
        
        # Registra a transação em ambas as contas
        self.__historico.append(
            f"Transferência enviada: -R${valor:.2f} para {conta_destino.titular} | Saldo: R${self.__saldo:.2f}"
        )
        conta_destino.__historico.append(
            f"Transferência recebida: +R${valor:.2f} de {self.titular} | Saldo: R${conta_destino.saldo:.2f}"
        )
        
        return f"Transferência de R${valor:.2f} para {conta_destino.titular} realizada."

    def extrato(self):
        """Método para visualizar o histórico de transações"""
        if not self.__historico:
            return "Nenhuma transação realizada."
        return "\n".join(self.__historico)


# Exemplo de uso da classe
if __name__ == "__main__":
    print("""\n
    ====================================
    BANCO PYTHON - DEMONSTRAÇÃO DE CONTA
    ====================================\n
    """)
    
    # Criando contas
    conta_joao = BankAccount("João Silva", 1000)
    conta_maria = BankAccount("Maria Souza", 500)
    
    print("Operações na conta do João:")
    print(conta_joao.depositar(300))     # Depósito
    print(conta_joao.sacar(150))         # Saque
    print(conta_joao.transferir(400, conta_maria))  # Transferência
    
    print("\nOperações na conta da Maria:")
    print(conta_maria.depositar(200))
    print(conta_maria.sacar(100))
    
    print("\nExtrato da conta do João:")
    print(conta_joao.extrato())
    
    print("\nExtrato da conta da Maria:")
    print(conta_maria.extrato())
