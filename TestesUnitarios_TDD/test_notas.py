import pytest

from notas import GerenciadorNotas


def test_media_correta():

    aluno = GerenciadorNotas()

    aluno.cadastrar_nota(8)
    aluno.cadastrar_nota(6)

    assert aluno.calcular_media() == 7


def test_nota_invalida_negativa():

    aluno = GerenciadorNotas()

    with pytest.raises(ValueError):
        aluno.cadastrar_nota(-1)


def test_nota_invalida_maior_que_dez():

    aluno = GerenciadorNotas()

    with pytest.raises(ValueError):
        aluno.cadastrar_nota(11)


def test_aprovado():

    aluno = GerenciadorNotas()

    aluno.cadastrar_nota(8)
    aluno.cadastrar_nota(8)

    assert aluno.verificar_situacao() == "Aprovado"


def test_recuperacao():

    aluno = GerenciadorNotas()

    aluno.cadastrar_nota(5)
    aluno.cadastrar_nota(6)

    assert aluno.verificar_situacao() == "Recuperação"


def test_reprovado():

    aluno = GerenciadorNotas()

    aluno.cadastrar_nota(2)
    aluno.cadastrar_nota(3)

    assert aluno.verificar_situacao() == "Reprovado"