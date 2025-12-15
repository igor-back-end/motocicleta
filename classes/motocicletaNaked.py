from .motocicleta import Motocicleta

class MotocicletaNaked(Motocicleta):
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
        if self._ligada and self._velocidade_atual >= 15:
            return "em altas velocidades se torna mais difícil mandar um grau, porém possível a depender do piloto."
        return "a agilidade da Naked permite mandar um grau facilmente em baixas velocidades."

    def rear_lift(self):
        return "A manobra é possível, mas o guidão largo e o centro de gravidade tornam-na perigosa."

    def exibir_dados(self):
        super().exibir_dados()