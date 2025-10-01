from data.uf.uf_model import Uf
from data.uf.uf_repo import UfRepo as uf_repo

class TestUfRepo:
    def test_create_table_uf(self, test_db):
        resultado = uf_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"
    
    def test_insert_uf(self, test_db):
        # Arrange
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        # Act
        id_uf_inserida = uf_repo.insert(uf_teste)
        # Assert
        uf_db = uf_repo.get_by_id(id_uf_inserida)
        assert uf_db is not None, "UF não deveria ser None após inserção"
        assert uf_db.id == id_uf_inserida, f"ID retornado ({uf_db.id}) deveria ser {id_uf_inserida}"
        assert uf_db.nome == uf_teste.nome, f"Nome retornado ({uf_db.nome}) deveria ser {uf_teste.nome}"
    
    def test_get_by_id(self, test_db):
        # Arrange
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)
        # Act
        uf_db = uf_repo.get_by_id(id_uf_inserida)
        # Assert
        assert uf_db is not None, "UF não deveria ser None ao buscar por ID"
        assert uf_db.id == id_uf_inserida, f"ID retornado ({uf_db.id}) deveria ser {id_uf_inserida}"
        assert uf_db.nome == uf_teste.nome, f"Nome retornado ({uf_db.nome}) deveria ser {uf_teste.nome}"

    def test_count_uf(self, test_db):
        # Arrange
        uf_repo.create_table()
        uf_teste1 = Uf(0, "Test UF")
        uf_repo.insert(uf_teste1)
        # Act
        count = uf_repo.count()
        # Assert
        assert count == 1, f"Count retornado ({count}) deveria ser 1"
    
    def test_get_all_uf(self, test_db):
        # Arrange
        uf_repo.create_table()
        uf_teste1 = Uf(0, "Test UF 1")
        uf_teste2 = Uf(0, "Test UF 2")
        id_uf1 = uf_repo.insert(uf_teste1)
        id_uf2 = uf_repo.insert(uf_teste2)
        # Act
        ufs = uf_repo.get_all()
        # Assert
        assert len(ufs) == 2, f"O tamanho da lista ({len(ufs)}) deveria ser 2"
        assert ufs[0].id == id_uf1, f"Primeira UF deveria ter id {id_uf1}, mas retornou {ufs[0].id}"
        assert ufs[0].nome == uf_teste1.nome, f"Primeira UF deveria ter nome {uf_teste1.nome}, mas retornou {ufs[0].nome}"
        assert ufs[1].id == id_uf2, f"Segunda UF deveria ter id {id_uf2}, mas retornou {ufs[1].id}"
        assert ufs[1].nome == uf_teste2.nome, f"Segunda UF deveria ter nome {uf_teste2.nome}, mas retornou {ufs[1].nome}"
        
    def test_get_by_name_uf(self, test_db):
        # Arrange
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        uf_repo.insert(uf_teste)
        # Act
        uf_db = uf_repo.get_by_name("Test UF")
        # Assert
        assert uf_db is not None, "UF não deveria ser None ao buscar por nome"
        assert uf_db.nome == uf_teste.nome, f"Nome retornado ({uf_db.nome}) deveria ser {uf_teste.nome}"   
        
    def test_update_uf(self, test_db):
        # Arrange
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)
        uf_inserida = uf_repo.get_by_id(id_uf_inserida)
        # Act
        uf_inserida.nome = nome_novo = "Updated UF"
        resultado = uf_repo.update(uf_inserida)
        # Assert
        uf_db = uf_repo.get_by_id(id_uf_inserida)
        assert resultado == True, "O update deveria retornar True"
        assert uf_db.nome == nome_novo, f"Nome atualizado deveria ser {nome_novo}, mas retornou {uf_db.nome}"
    
    def test_delete_uf(self, test_db):
        # Arrange
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)
        # Act
        resultado = uf_repo.delete(id_uf_inserida)
        # Assert
        uf_db = uf_repo.get_by_id(id_uf_inserida)
        assert resultado == True, "O delete deveria retornar True"
        assert uf_db is None, f"UF de id {id_uf_inserida} deveria ter sido deletada, mas ainda existe"
