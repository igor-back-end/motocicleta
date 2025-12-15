# Sistema de Gerenciamento de Motocicletas (POO)

Este projeto foi desenvolvido como parte da disciplina de **Programação Orientada a Objetos (POO)**. O objetivo é demonstrar a aplicação prática dos quatro pilares da POO: **Abstração, Encapsulamento, Herança e Polimorfismo**, utilizando o tema "Motocicletas".

## 🏍️ Sobre o Projeto

O sistema simula o comportamento de diferentes tipos de motocicletas, permitindo ligar, desligar, acelerar, frear e realizar manobras específicas (polimorfismo).

### Estrutura de Classes

*   **`Motocicleta` (Classe Abstrata ou Base)**: Define os atributos comuns (marca, modelo, cilindrada, etc.) e métodos gerais (ligar, acelerar).
*   **`MotocicletaEsportiva`**: Herda de `Motocicleta`. Especializada em velocidade e torque.
*   **`MotocicletaNaked`**: Herda de `Motocicleta`. Versátil para uso urbano e estrada.
*   **`MotocicletaCustom`**: Herda de `Motocicleta`. Focada em conforto e estilo estradeiro.

## 📚 Pilares de POO Aplicados

1.  **Abstração**: A classe `Motocicleta` define o modelo geral de uma moto, escondendo a complexidade interna e expondo apenas o necessário (métodos como `ligar`, `acelerar`). Métodos abstratos como `wheelie` (grau) forçam as subclasses a implementarem seus próprios comportamentos.
2.  **Encapsulamento**: Atributos como `_velocidade_atual` e `_ligada` são protegidos (indicado pelo `_`), sendo manipulados apenas através de métodos seguros como `acelerar()` e `frear()`, garantindo a integridade do estado do objeto.
3.  **Herança**: As classes específicas (`MotocicletaEsportiva`, etc.) herdam características e comportamentos da classe base `Motocicleta`, reaproveitando código e estendendo funcionalidades.
4.  **Polimorfismo**: Diferentes tipos de motos reagem de maneira diferente às mesmas ações. Por exemplo, cada moto tem uma implementação única para as manobras `wheelie()` e `rear_lift()`, e o corte de giro produz sons diferentes dependendo do número de cilindros.

## 🚀 Como Executar

Certifique-se de ter o Python instalado.

1.  Execute o arquivo principal:
    ```bash
    python main.py
    ```

## 📋 Exemplo de Uso

Ao executar o `main.py`, o script irá:
1.  Instanciar objetos de diferentes tipos de motos.
2.  Demonstrar o encapsulamento ao tentar interagir com a moto.
3.  Exibir o polimorfismo executando manobras e sons específicos de cada modelo.

---
**Autor**: Francisco Igor
