# Exercício 3: Sistema de Cadastro de Usuários
# Objetivo: Testar validações de regras de negócio usando assertRaises.
# • Tarefa: Crie uma função cadastrar_senha(senha).
# ‣ A senha deve ter pelo menos 8 caracteres.
# ‣ Se a senha for menor que isso, a função deve levantar um ValueError com a
# mensagem “Senha muito curta”.
# • Desafio:
# ‣ Teste de Sucesso: Verifique se uma senha de 10 caracteres não levanta erro (ou
# simplesmente passa).
# ‣ Teste de Exceção: Use with self.assertRaises(ValueError): para garantir
# que tentar cadastrar a senha “123” interrompa o processo corretamente.

import unittest

def cadastrar_senha(senha):
    if len(senha) < 8:
        raise ValueError("Senha muito curta. A senha deve possuir no mínimo 8 digitos.")
    
    return "Senha cadastrada com sucesso!"

class TestCadastroSenha(unittest.TestCase):
    def test_sucesso(self):
        # Arrange
        senha = "ABCDEFGHIJ"
        resultado_esperado = "Senha cadastrada com sucesso"
        # Act
        resultado = cadastrar_senha(senha)

    def test_senha_muito_curta(self):
        # Arrange
        senha = "123"
        
        # Act e Assert
        with self.assertRaises(ValueError):
            cadastrar_senha(senha)

if __name__ == "__main__":
    unittest.main()