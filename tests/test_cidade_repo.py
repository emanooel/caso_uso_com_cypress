from data.uf.uf_repo import UfRepo as uf_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf

class TestCidadeRepo:
    def test_create_table_cidade(self, test_db):
        resultado = cidade_repo.create_table()
        assert resultado == True, "A criação da tabela cidade deveria retornar True"
        
    def test_insert_cidade(self, test_db):
        # Arrange
        cidade_teste = self._montar_cidade1()
        # Act
        id_cidade = cidade_repo.insert(cidade_teste)
        # Assert
        cidade_db = cidade_repo.get_by_id(id_cidade)
        cidade_teste.id = id_cidade
        self._assert_cidades(esperado=cidade_teste, obtido=cidade_db)
  
    def test_get_by_id(self, test_db):
        # Arrange
        cidade_teste = self._montar_cidade1()
        id_cidade = cidade_repo.insert(cidade_teste)
        cidade_teste.id = id_cidade
        # Act
        cidade_db = cidade_repo.get_by_id(id_cidade)
        # Assert
        self._assert_cidades(esperado=cidade_teste, obtido=cidade_db)

    def test_get_all_paged(self, test_db):
        # Arrange
        cidade1 = self._montar_cidade1()
        cidade2 = self._montar_cidade2()
        id_cidade1 = cidade_repo.insert(cidade1)
        id_cidade2 = cidade_repo.insert(cidade2)
        cidade1.id = id_cidade1
        cidade2.id = id_cidade2
        # Act
        cidades = cidade_repo.get_all_paged(page_number=1, page_size=1)
        # Assert
        assert len(cidades) == 1, f"Quantidade de cidades deveria ser 1, mas retornou {len(cidades)}"
        self._assert_cidades(esperado=cidade1, obtido=cidades[0])
  
    def test_search_paged(self, test_db):
        # Arrange
        cidade1 = self._montar_cidade1()
        cidade2 = self._montar_cidade2()
        id_cidade1 = cidade_repo.insert(cidade1)
        id_cidade2 = cidade_repo.insert(cidade2)
        cidade1.id = id_cidade1
        cidade2.id = id_cidade2
        cidades_esperadas = [cidade1, cidade2]
        # Act
        resultado = cidade_repo.search_paged("Test", page_number=1, page_size=2)
        # Assert
        assert (tamanho := len(resultado)) == 2, f"Deveria retornar 2 cidades, mas retornou {tamanho}"
        for i in range(tamanho):
            self._assert_cidades(esperado=cidades_esperadas[i], obtido=resultado[i])
  
    def test_count_cidade(self, test_db):
        # Arrange
        cidade1 = self._montar_cidade1()
        cidade2 = self._montar_cidade2()
        cidade_repo.insert(cidade1)
        cidade_repo.insert(cidade2)
        # Act
        count = cidade_repo.count()
        # Assert
        assert count == 2, f"Quantidade de cidades deveria ser 2, mas retornou {count}"
    
    def test_get_all_cidade(self, test_db):
        # Arrange
        cidade1 = self._montar_cidade1()
        cidade2 = self._montar_cidade2()
        id_cidade1 = cidade_repo.insert(cidade1)
        id_cidade2 = cidade_repo.insert(cidade2)
        cidade1.id = id_cidade1
        cidade2.id = id_cidade2
        cidades_esperadas = [cidade1, cidade2]
        # Act
        cidades = cidade_repo.get_all()
        # Assert
        assert (tamanho := len(cidades)) == 2, f"Quantidade de cidades deveria ser 1, mas retornou {tamanho}"
        for i in range(tamanho):
            self._assert_cidades(esperado=cidades_esperadas[i], obtido=cidades[i])
           
    def test_update_cidade(self, test_db):
        # Arrange
        cidade = self._montar_cidade1()
        id_cidade = cidade_repo.insert(cidade)
        cidade_db = cidade_repo.get_by_id(id_cidade)
        # Act
        cidade_db.nome = "Cidade Atualizada"
        resultado = cidade_repo.update(cidade_db)
        cidade_atualizada = cidade_repo.get_by_id(id_cidade)
        # Assert
        assert resultado == True, f"Atualização da cidade de id {id_cidade} deveria retornar True"
        assert cidade_atualizada.nome == "Cidade Atualizada", f"Nome da cidade deveria ser 'Cidade Atualizada', mas retornou '{cidade_atualizada.nome}'"
    
    def test_delete_cidade(self, test_db):
        # Arrange
        cidade = self._montar_cidade1()
        id_cidade = cidade_repo.insert(cidade)
        # Act
        resultado = cidade_repo.delete(id_cidade)
        # Assert
        assert resultado == True, f"Deleção da cidade de id {id_cidade} deveria retornar True"
        cidade_db = cidade_repo.get_by_id(id_cidade)
        assert cidade_db is None, f"Cidade de id {id_cidade} deveria ter sido deletada, mas ainda existe"
        
    def _montar_cidade1(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)
        cidade_repo.create_table()
        return Cidade(0, "Test Cidade", Uf(id_uf_inserida, "Test UF"))
    
    def _montar_cidade2(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF 2")
        id_uf_inserida = uf_repo.insert(uf_teste)
        cidade_repo.create_table()
        return Cidade(0, "Test Cidade 2", Uf(id_uf_inserida, "Test UF 2"))

    def _assert_cidades(self, esperado: Cidade, obtido: Cidade):
        assert obtido is not None, "Cidade não deveria ser None após operação"
        assert obtido.id == esperado.id, f"ID da cidade deveria ser {esperado.id}, mas retornou {obtido.id}"
        assert obtido.nome == esperado.nome, f"Nome da cidade deveria ser '{esperado.nome}', mas retornou '{obtido.nome}'"
        assert obtido.id_uf.id == esperado.id_uf.id, f"UF da cidade deveria ser {esperado.id_uf.id}, mas retornou {obtido.id_uf.id}"
        assert obtido.id_uf.nome == esperado.id_uf.nome, f"Nome da UF da cidade deveria ser '{esperado.id_uf.nome}', mas retornou '{obtido.id_uf.nome}'"
