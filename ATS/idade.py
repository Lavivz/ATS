# Exercício 1: O Verificador de Idade
# Objetivo: Praticar a estrutura básica e assertEqual.
# • Tarefa: Crie uma função pode_dirigir(idade) que retorna True se a idade for
# maior ou igual a 18, e False caso contrário.
# • Desafio: Escreva uma classe de teste com dois métodos: um para testar um caso
# positivo (ex: 20 anos) e outro para um caso negativo (ex: 16 anos).

import unittest

def pode_dirigir(idade):
    return idade >= 18 if True else False

class TestPodeDirigir(unittest.TestCase):
    def test_dirigir(self):
         # Arrange:
        idade = 20
        resultado_esperado = True
        # Act:
        test_1 = pode_dirigir(20)
        # Assert:
        self.assertEqual(test_1, resultado_esperado)

    def test_dirigir2(self):
         # Arrange
        idade = 16
        resultado_esperado = False
         # Act:
        teste_2 = pode_dirigir(16)
        # Assert:
        self.assertEqual(teste_2, resultado_esperado)

if __name__ == "__main__":
    unittest.main() 