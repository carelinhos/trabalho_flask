from flask import Flask, render_template, request, redirect, session, flash, url_for

class Cliente:
   def __init__(self,
      Nome: str,
      CPF: str
                ):


      self.Nome=Nome
      self.CPF=CPF



from abc import ABC, abstractmethod


class Conta(ABC):
    def __init__(self,agencia, numero, titular:Cliente, saldo=0.0):
        self.agencia = agencia
        self.numero = numero
        self.titular=titular
        self.saldo = saldo

    @abstractmethod
    def sacar(self, valor: float):
        pass

    @abstractmethod
    def depositar(self, valor: float):
        pass

    @abstractmethod
    def transferir(self, valor: float, conta_destino):
        pass




class ContaCorrente(Conta):
    def __init__(self, numero, titular, saldo=0.0, limite=500.0):
        super().__init__(numero, titular, saldo)
        self.limite = limite

    def sacar(self, valor):
        if valor <= self.saldo + self.limite:
            self.saldo -= (valor+ 1,00)
            print(f"Saque de R${valor:.2f} realizado com sucesso!")
        else:
            print("Saldo insuficiente para saque.")

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R${valor:.2f} realizado com sucesso!")

    def transferir(self, valor, conta_destino):
        if valor <= self.saldo + self.limite:
            self.saldo -= valor
            conta_destino.depositar(valor)
            print(f"Transferência de R${valor:.2f} realizada para {conta_destino.titular}.")
        else:
            print("Saldo insuficiente para transferência.")



class ContaSalario(Conta):
    def __init__(self, numero, titular, saldo=0.0, empresa=""):
        super().__init__(numero, titular, saldo)
        self.empresa = empresa

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso!")
        else:
            print("Saldo insuficiente.")

    def depositar(self, valor):
        print("Depósito não permitido diretamente. Apenas a empresa pode depositar.")

    def deposito_empresa(self, valor):
        self.saldo += valor
        print(f"Depósito de salário R${valor:.2f} realizado pela empresa {self.empresa}.")

    def transferir(self, valor, conta_destino):
        print("Transferências não são permitidas em conta salário.")




class ContaPoupanca(Conta):
    def __init__(self, numero, titular, saldo=0.0, rendimento=0.005):
        super().__init__(numero, titular, saldo)
        self.rendimento = rendimento  # 0.5% ao mês

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso!")
        else:
            print("Saldo insuficiente para saque.")

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R${valor:.2f} realizado com sucesso!")

    def transferir(self, valor, conta_destino):
        if valor <= self.saldo:
            self.saldo -= valor
            conta_destino.depositar(valor)
            print(f"Transferência de R${valor:.2f} realizada para {conta_destino.titular}.")
        else:
            print("Saldo insuficiente para transferência.")

    def render_juros(self):
        ganho = self.saldo * self.rendimento
        self.saldo += ganho
        print(f"Rendimento aplicado: R${ganho:.2f}")


clientes = []


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('lista.html', titulo='Clientes', clientes=clientes)

@app.route('/cadastro',methods=['GET','POST'])
def cadastro():
 if request.method == 'POST':
  return redirect(url_for('criar'))
 elif request.method == 'GET':
     return clientes


@app.route('/saldo', methods=['GET'])
def saldo():
    saldo = request.args.get('saldo')
    print(saldo)


@app.route('/criar', methods=['POST',])
def criar():
    nome = request.form['nome']
    CPF=request.form['CPF']
    novo_cliente=Cliente(nome, CPF)
    clientes.append(novo_cliente)
    return redirect(url_for('index'))





app.run(debug=True)