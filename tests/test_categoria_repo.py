import sys
import os
from data.categoria.categoria_model import Categoria
from data.categoria.categoria_repo import CategoriaRepo as categoria_repo

class TestCategoriacategoria_repo:
    def test_create_table_categoria(self, test_db):
        resultado = categoria_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar None"

    def test_insert_categoria(self, test_db):
        # Arrange
        categoria_repo.create_table()
        categoria_teste = Categoria(0, "Test Categoria", "descricao teste")
        # Act
        id_categoria_inserida = categoria_repo.insert(categoria_teste)
        categoria_teste.id = id_categoria_inserida
        # Assert
        categoria_db = categoria_repo.get_by_id(id_categoria_inserida)
        self._assert_categorias(esperado=categoria_teste, obtido=categoria_db)
    
    def test_get_by_id(self, test_db):
        # Arrange
        categoria_repo.create_table()
        categoria_teste = Categoria(0, "Test Categoria", "descricao teste")
        id_categoria_inserida = categoria_repo.insert(categoria_teste)
        categoria_teste.id = id_categoria_inserida
        # Act
        categoria_db = categoria_repo.get_by_id(id_categoria_inserida)
        # Assert
        self._assert_categorias(esperado=categoria_teste, obtido=categoria_db)
        
    def test_get_all_paged(self, test_db):
        # Arrange
        categoria_repo.create_table()
        categoria_teste1 = Categoria(0, "Test Categoria 1", "descricao teste")
        categoria_teste2 = Categoria(0, "Test Categoria 2", "descricao teste")
        id_categoria1 = categoria_repo.insert(categoria_teste1)
        id_categoria2 = categoria_repo.insert(categoria_teste2)
        categoria_teste1.id = id_categoria1
        categoria_teste2.id = id_categoria2
        categorias_esperadas = [categoria_teste1, categoria_teste2]
        # Act
        categoria = categoria_repo.get_all_paged(page_number=1, page_size=10)
        # Assert
        assert (resultado := len(categoria)) == 2, "Deveria retornar duas categoria"
        for i in range(resultado):
            self._assert_categorias(esperado=categorias_esperadas[i], obtido=categoria[i])

    def test_search_paged(self, test_db):
        # Arrange
        categoria_repo.create_table()
        categoria_teste1 = Categoria(0, "Test Categoria 1", "descricao teste")
        categoria_teste2 = Categoria(0, "Test Categoria 2", "descricao teste")
        id_categoria1 = categoria_repo.insert(categoria_teste1)
        id_categoria2 = categoria_repo.insert(categoria_teste2)
        categoria_teste1.id = id_categoria1
        categoria_teste2.id = id_categoria2
        categorias_esperadas = [categoria_teste1, categoria_teste2]
        # Act
        categoria = categoria_repo.search_paged(termo="Test", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(categoria)) == 2, "Deveria retornar duas categoria"
        for i in range(resultado):
            self._assert_categorias(esperado=categorias_esperadas[i], obtido=categoria[i])

    def test_count_categoria(self, test_db):
        # Arrange     
        categoria_repo.create_table()
        categoria_teste1 =  Categoria(0, "Test Categoria", "descricao teste")
        categoria_repo.insert(categoria_teste1)
        # Act
        count = categoria_repo.count()
        # Assert
        assert count == 1, "Contagem de categoria deveria ser igual a 1"
    
    def test_get_all_categoria(self, test_db):
        # Arrange
        categoria_repo.create_table()
        categoria_teste1 = Categoria(0, "Test Categoria 1", "descricao teste")
        categoria_teste2 = Categoria(0, "Test Categoria 2", "descricao teste")
        id_categoria1 = categoria_repo.insert(categoria_teste1)
        id_categoria2 = categoria_repo.insert(categoria_teste2)
        categoria_teste1.id = id_categoria1
        categoria_teste2.id = id_categoria2
        categorias_esperadas = [categoria_teste1, categoria_teste2]
        # Act
        categoria = categoria_repo.get_all()
        # Assert
        assert (resultado := len(categoria)) == 2, "Deveria retornar duas categoria"
        for i in range(resultado):
            self._assert_categorias(esperado=categorias_esperadas[i], obtido=categoria[i])
            
    def test_update_categoria(self, test_db):
        # Arrange
        categoria_repo.create_table()
        categoria_teste = Categoria(0, "Test Categoria", "descricao teste")
        id_categoria_inserida = categoria_repo.insert(categoria_teste)
        categoria_inserida = categoria_repo.get_by_id(id_categoria_inserida)
        # Act
        categoria_inserida.nome = "Updated Categoria"
        resultado = categoria_repo.update(categoria_inserida)
        # Assert
        assert resultado == True, "Atualização da UF deveria retornar True"
        categoria_db = categoria_repo.get_by_id(id_categoria_inserida)
        assert categoria_db.nome == "Updated Categoria", "Nome da categoria atualizada deveria ser 'Updated Categoria"
    
    def test_delete_categoria(self, test_db):
        # Arrange
        categoria_repo.create_table()
        categoria_teste = Categoria(0, "Test Categoria", "descricao teste")
        id_categoria_inserida = categoria_repo.insert(categoria_teste)
        # Act
        resultado = categoria_repo.delete(id_categoria_inserida)
        # Assert
        assert resultado == True, "Deleção da categoria deveria retornar True"
        categoria_db = categoria_repo.get_by_id(id_categoria_inserida)
        assert categoria_db is None, "categoria deveria ser None após deleção"
        
    def _assert_categorias(self, esperado: Categoria, obtido: Categoria):
        assert obtido is not None, "Categoria não deveria ser None após inserção"
        assert obtido.id == esperado.id, f"Esperado id {esperado.id}, obtido {obtido.id}"
        assert obtido.nome == esperado.nome, f"Esperado nome '{esperado.nome}', obtido '{obtido.nome}'"
        assert obtido.descricao == esperado.descricao, f"Esperado descrição '{esperado.descricao}', obtido '{obtido.descricao}'"
