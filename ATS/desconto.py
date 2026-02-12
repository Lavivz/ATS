# Exercício 2: Calculadora de Descontos
# Objetivo: Praticar lógica de negócio e múltiplos asserts.
# • Tarefa: Crie uma função calcular_desconto(valor, percentual).
# ‣ Se o percentual for maior que 50%, a função deve limitar o desconto a 50%
# (regra de negócio).
# • Desafio: Crie testes para:
# ‣ Um desconto comum (ex: 10% de 100).
# ‣ O limite de segurança (ex: tentar aplicar 70% de desconto e verificar se o
# resultado reflete apenas 50%).
# ‣ Um valor de produto zero.

import unittest

def calcular_desconto(valor, percentual):
    if percentual > 50:
        percentual = 50
    
    desconto = valor * (percentual / 100)
    return valor - desconto


class TestCalcularDesconto(unittest.TestCase):

    def test_descontocomum(self):
        # Arrange
        valor = 100
        percentual = 10
        resultado_esperado = 90
        # Act
        resultado = calcular_desconto(valor, percentual)
        # Assert
        self.assertEqual(resultado, resultado_esperado)


    def test_limitemax(self):
        # Arrange 
        valor = 100
        percentual = 70 
        resultado_esperado = 50
        # Act 
        resultado = calcular_desconto(valor, percentual)
        # Assert
        self.assertEqual(resultado, resultado_esperado)


    def test_valorzero(self):
        # Arrange 
        valor = 0
        percentual = 30
        resultado_esperado = 0
        # Act 
        resultado = calcular_desconto(valor, percentual)
        # Assert 
        self.assertEqual(resultado, resultado_esperado)


if __name__ == "__main__":
    unittest.main()

