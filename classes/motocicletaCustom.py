from .motocicleta import Motocicleta

class MotocicletaCustom(Motocicleta):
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
        if self._ligada and self._velocidade_atual < 30: 
            return "risco de dano ao chassi e suspensão inapropriada."
        return "esse tipo de moto não foi feito para manobras acrobáticas."

    def rear_lift(self):
        return "perigoso e desaconselhavél, freios inapropriados."

    def exibir_dados(self):
        super().exibir_dados()