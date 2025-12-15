from abc import ABC, abstractmethod

class Motocicleta(ABC):
    def __init__(self, marca, modelo, cilindrada, cor, num_cilindros, vel_max):
        self._marca = marca       
        self._modelo = modelo
        self._cilindrada = cilindrada 
        self._cor = cor
        self._num_cilindros = num_cilindros
        self._velocidade_max = vel_max

        self._velocidade_atual = 0 
        self._ligada = False

    def ligar(self):
        if self._ligada == False:
            self._ligada = True
            return f"[{self._modelo}] ligada, pronta para rodar!"
        return f"[{self._modelo}] já está ligada."

    def desligar(self):
        if self._ligada == True:
            if self._velocidade_atual > 0:
                 return f"[{self._modelo}] pare a moto antes de desligar."
            self._ligada = False
            return f"[{self._modelo}] desligada."
        return f"[{self._modelo}] já está desligada."

    def acelerar(self, incremento):
        if self._ligada == False:
            return f"[{self._modelo}] não é possível acelerar, pois a moto está desligada."
        
        nova_velocidade = self._velocidade_atual + incremento

        if nova_velocidade <= self._velocidade_max:
            self._velocidade_atual = nova_velocidade
            return f"[{self._modelo}] acelerando... (+{incremento} km/h) \n[{self._modelo}] velocidade atual: {self._velocidade_atual} km/h."
        else:
            self._velocidade_atual = self._velocidade_max
            return f"[{self._modelo}] acelerrando... (+{self._velocidade_atual} km/h) \n[{self._modelo}] velocidade máxima atingida: {self._velocidade_max} km/h!"
            
    def frear(self, decremento):
        if self._velocidade_atual == 0:
            return f"[{self._modelo}] a moto já está parada."

        self._velocidade_atual = max(0, self._velocidade_atual - decremento)

        if self._velocidade_atual == 0:
             return f"[{self._modelo}] freando... (-{decremento} km/h) \n[{self._modelo}] parada!"
            
        return f"[{self._modelo}] freando... (-{decremento} km/h) \n[{self._modelo}] velocidade atual: {self._velocidade_atual} km/h."

    def cortar_giro(self):
        if self._ligada == False:
            return "não é possível cortar giro, pois a moto está desligada."
        
        som = ""
        if self._num_cilindros == 1:
            som = "POPT-POPT-VROOOM! (Som grave)"
        elif self._num_cilindros == 2:
            som = "VROOOM-VROOOM-TCHA-TCHA! (Som pulsante)"
        elif self._num_cilindros >= 3:
            som = "VRIIIIIIIM-POP-POP! (Som agudo, similar a carro de corrida)"
        
        return som

    @abstractmethod
    def wheelie(self):
        """Manobra: Levantar pneu dianteiro. Comportamento polimórfico obrigatório."""
        pass
        
    @abstractmethod
    def rear_lift(self):
        """Manobra: Levantar pneu traseiro. Comportamento polimórfico obrigatório."""
        pass

    def exibir_dados(self):
        print(f"\n--- Dados da Motocicleta ({self._modelo}) ---")
        print(f"Marca: {self._marca} | Modelo: {self._modelo}")
        print(f"Cilindrada: {self._cilindrada}cc | Cor: {self._cor}")
        print(f"Velocidade Máx: {self._velocidade_max} km/h | Cilindros: {self._num_cilindros}")
        print(f"Status Atual: {'Ligada' if self._ligada else 'Desligada'} | Vel: {self._velocidade_atual} km/h")

    def __str__(self):
        return f"{self._modelo} ({self._cilindrada}cc)"