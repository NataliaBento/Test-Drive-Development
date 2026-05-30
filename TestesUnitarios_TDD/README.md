# Atividade – Desenvolvimento Orientado a Testes (TDD)

## Aluna

Natalia Bento

## Disciplina

Verificação e validação de software

## Cenário Escolhido

Sistema de Gerenciamento de Notas

---

# Objetivo

Desenvolver um sistema simples em Python utilizando a metodologia TDD (Test Driven Development) e testes unitários com Pytest.

---

# Funcionalidades Implementadas

* Cadastro de notas;
* Cálculo da média do aluno;
* Verificação da situação do aluno;
* Validação de notas inválidas.

---

# Regras de Negócio

* Média maior ou igual a 7: Aprovado;
* Média entre 5 e 6,9: Recuperação;
* Média menor que 5: Reprovado;
* Apenas notas entre 0 e 10 são permitidas.

---

# Estrutura do Projeto

```text
projeto_tdd/
│
├── notas.py
├── test_notas.py
├── README.md
└── Evidencias_TDD.pdf
```

---

# Aplicação do TDD

O desenvolvimento foi realizado seguindo o ciclo RED → GREEN → REFACTOR.

## RED

Inicialmente foi criado um teste unitário para validar o cálculo da média de um aluno.

Como a implementação ainda não existia, a execução do teste resultou em falha, demonstrando o comportamento esperado da etapa RED.

## GREEN

Após a falha inicial, foi implementado apenas o código mínimo necessário para que o teste passasse com sucesso.

Nessa etapa foram criados os métodos básicos responsáveis pelo cadastro das notas e cálculo da média.

## REFACTOR

Com os testes aprovados, o código foi refatorado para melhorar sua qualidade e legibilidade sem alterar seu comportamento.

Foram adicionadas validações para notas inválidas, verificação da situação do aluno e novos testes para garantir a cobertura das regras de negócio.

---

# Testes Implementados

| Teste                            | Objetivo                          |
| -------------------------------- | --------------------------------- |
| test_media_correta               | Validar o cálculo da média        |
| test_nota_invalida_negativa      | Validar nota menor que zero       |
| test_nota_invalida_maior_que_dez | Validar nota maior que dez        |
| test_aprovado                    | Verificar situação de aprovação   |
| test_recuperacao                 | Verificar situação de recuperação |
| test_reprovado                   | Verificar situação de reprovação  |

---

# Execução dos Testes

Instalação da dependência:

```bash
pip install pytest
```

Execução dos testes:

```bash
pytest -v
```

Todos os testes devem ser executados com sucesso ao final da implementação.

---

# Evidências

As evidências da execução do ciclo TDD, incluindo as etapas RED, GREEN e REFACTOR, encontram-se no arquivo:

**Evidencias_TDD.pdf**

---

# Conclusão

A atividade permitiu aplicar os conceitos de Test Driven Development por meio da criação de testes unitários antes da implementação das funcionalidades. O processo garantiu a validação contínua das regras de negócio e demonstrou a importância dos testes automatizados para a qualidade do software.
