import pytest

from biblioteca import Biblioteca, Livro


def test_adicionar_livro_com_dados_validos():
    biblioteca = Biblioteca()

    livro = biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    assert isinstance(livro, Livro)
    assert livro.titulo == "Dom Casmurro"
    assert livro.autor == "Machado de Assis"
    assert livro.disponivel is True


def test_adicionar_livro_remove_espacos_externos():
    biblioteca = Biblioteca()

    livro = biblioteca.adicionar_livro("  O Hobbit  ", "  J. R. R. Tolkien  ")

    assert livro.titulo == "O Hobbit"
    assert livro.autor == "J. R. R. Tolkien"


def test_adicionar_livro_com_titulo_vazio():
    biblioteca = Biblioteca()

    with pytest.raises(ValueError, match="título"):
        biblioteca.adicionar_livro("", "Autor")


def test_adicionar_livro_com_titulo_apenas_espacos():
    biblioteca = Biblioteca()

    with pytest.raises(ValueError, match="título"):
        biblioteca.adicionar_livro("   ", "Autor")


def test_adicionar_livro_com_autor_vazio():
    biblioteca = Biblioteca()

    with pytest.raises(ValueError, match="autor"):
        biblioteca.adicionar_livro("O Pequeno Príncipe", "")

def test_adicionar_livro_com_autor_apenas_espacos():
    biblioteca = Biblioteca()

    with pytest.raises(ValueError, match="autor"):
        biblioteca.adicionar_livro("O Pequeno Príncipe", "   ")


def test_impedir_cadastro_de_titulo_duplicado():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    with pytest.raises(ValueError, match="Já existe"):
        biblioteca.adicionar_livro("Dom Casmurro", "Outro Autor")

    assert biblioteca.quantidade_livros() == 1

def test_impedir_duplicidade_ignorando_maiusculas():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    with pytest.raises(ValueError, match="Já existe"):
        biblioteca.adicionar_livro("DOM CASMURRO", "Machado de Assis")

    assert biblioteca.quantidade_livros() == 1


def test_buscar_livro_existente():
    biblioteca = Biblioteca()
    livro = biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    resultado = biblioteca.buscar_livro("Dom Casmurro")

    assert resultado is livro


def test_buscar_livro_inexistente():
    biblioteca = Biblioteca()

    resultado = biblioteca.buscar_livro("Livro Inexistente")

    assert resultado is None


def test_buscar_livro_ignorando_maiusculas():
    biblioteca = Biblioteca()
    livro = biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    resultado = biblioteca.buscar_livro("dOm cAsMuRrO")

    assert resultado is livro


def test_buscar_livro_ignorando_espacos_externos():
    biblioteca = Biblioteca()
    livro = biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    resultado = biblioteca.buscar_livro("   Dom Casmurro   ")

    assert resultado is livro


def test_emprestar_livro_disponivel():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    livro = biblioteca.emprestar_livro("Dom Casmurro")

    assert livro.titulo == "Dom Casmurro"
    assert livro.disponivel is False


def test_emprestar_livro_inexistente():
    biblioteca = Biblioteca()

    with pytest.raises(KeyError):
        biblioteca.emprestar_livro("Livro Inexistente")


def test_impedir_emprestimo_de_livro_ja_emprestado():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")
    biblioteca.emprestar_livro("Dom Casmurro")

    with pytest.raises(ValueError, match="emprestado"):
        biblioteca.emprestar_livro("Dom Casmurro")


def test_emprestar_livro_ignorando_maiusculas():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    livro = biblioteca.emprestar_livro("DOM casmurro")

    assert livro.titulo == "Dom Casmurro"
    assert livro.disponivel is False


def test_devolver_livro_emprestado():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")
    biblioteca.emprestar_livro("Dom Casmurro")

    livro = biblioteca.devolver_livro("Dom Casmurro")

    assert livro.titulo == "Dom Casmurro"
    assert livro.disponivel is True


def test_devolver_livro_inexistente():
    biblioteca = Biblioteca()

    with pytest.raises(KeyError):
        biblioteca.devolver_livro("Livro Inexistente")


def test_impedir_devolucao_de_livro_ja_disponivel():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    with pytest.raises(ValueError, match="disponível"):
        biblioteca.devolver_livro("Dom Casmurro")


def test_realizar_emprestimo_e_devolucao_em_sequencia():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")

    biblioteca.emprestar_livro("Dom Casmurro")
    livro = biblioteca.devolver_livro("Dom Casmurro")

    assert livro.disponivel is True
    assert biblioteca.emprestar_livro("Dom Casmurro").disponivel is False


def test_listar_todos_os_livros():
    biblioteca = Biblioteca()
    livro1 = biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")
    livro2 = biblioteca.adicionar_livro("O Hobbit", "J. R. R. Tolkien")

    livros = biblioteca.listar_livros()

    assert livros == [livro1, livro2]


def test_listar_livros_disponiveis():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")
    livro2 = biblioteca.adicionar_livro("O Hobbit", "J. R. R. Tolkien")
    biblioteca.emprestar_livro("Dom Casmurro")

    disponiveis = biblioteca.listar_livros_disponiveis()

    assert disponiveis == [livro2]


def test_quantidade_total_de_livros():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")
    biblioteca.adicionar_livro("O Hobbit", "J. R. R. Tolkien")
    biblioteca.adicionar_livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry")

    assert biblioteca.quantidade_livros() == 3


def test_quantidade_de_livros_disponiveis():
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis")
    biblioteca.adicionar_livro("O Hobbit", "J. R. R. Tolkien")
    biblioteca.adicionar_livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry")
    biblioteca.emprestar_livro("O Hobbit")

    assert biblioteca.quantidade_disponiveis() == 2

def test_biblioteca_nova_nao_possui_livros():
    biblioteca = Biblioteca()

    assert biblioteca.listar_livros() == []
    assert biblioteca.listar_livros_disponiveis() == []
    assert biblioteca.quantidade_livros() == 0
    assert biblioteca.quantidade_disponiveis() == 0
