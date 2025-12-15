from classes import MotocicletaEsportiva, MotocicletaNaked, MotocicletaCustom

print("\n--- Sistema de Motocicletas POO (Completo) ---")

esportiva = MotocicletaEsportiva("Yamaha", "R3", 300, "Azul", 2, 200)
naked = MotocicletaNaked("Yamaha", "MT-09", 900, "Preta", 3, 240)
custom = MotocicletaCustom("Honda", "POP", 110, "Vermelha", 1, 110)

motos = [esportiva, naked, custom]

print("\n## 1. Demonstração de Herança e Encapsulamento ##")
for moto in motos:
    print(f"\n=> Interagindo com: {moto._modelo}")
    print(moto.ligar())
    print(moto.acelerar(110))
    print(moto.frear(50))
    print(moto.desligar())
    print(moto.frear(60))
    print(moto.desligar())
    print("-" * 30)

print("\n## 2. Polimorfismo de Comportamento (Manobras e Sons) ##")
for moto in motos:
    moto.ligar()
    
    print(f"\n--- {moto._modelo} ({moto._cilindrada}cc, {moto._num_cilindros} cilindro(s)) ---")
    
    print(f"Corte de giro: {moto.cortar_giro()}")
    print(f"Mandar um grau: {moto.wheelie()}") 
    print(f"Mandar um RL: {moto.rear_lift()}")
    
    moto.exibir_dados()
    moto.desligar()

print("\n--- Fim da Demonstração ---")