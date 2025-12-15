from .motocicleta import Motocicleta

class MotocicletaEsportiva(Motocicleta):
    def __init__(self, marca, modelo, cilindrada, cor, num_cilindros, vel_max):
        super().__init__(
            marca, 
            modelo, 
            cilindrada, 
            cor, 
            num_cilindros, 
            vel_max
        )

    def wheelie(self):
        if self._ligada and self._velocidade_atual >= 40:
            return "o alto torque e a potência facilitam a manobra acima de 40 km/h."
        return "melhor de executar em velocidades maiores."

    def rear_lift(self):
        if self._ligada and self._velocidade_atual >= 60:
            return "a moto é projetada para este tipo de frenagem esportiva, mas exige domínio do piloto."
        return "eficiente, porém necessita de mais velocidade para demonstrar melhor eficácia dos freios."

    def exibir_dados(self):
        super().exibir_dados()