from data.servico.servico_model import Servico
from data.servico.servico_repo import ServicoRepo as servico_repo
class TestServicoRepo:
    def test_create_table_servico(self, test_db):
        resultado = servico_repo.create_table()
        assert resultado == True, "A criação do tabela deveria retornar None"

    def test_insert_servico(self, test_db):
        # Arrange 
        servico_repo.create_table()
        servico_teste = Servico(0, "Test Servico")
        # Act
        id_servico_inserido = servico_repo.insert(servico_teste)
        # Assert
        servico_db = servico_repo.get_by_id(id_servico_inserido)
        assert servico_db is not None, "servico não deveria ser None após inserção"
        assert servico_db.id == id_servico_inserido, f"ID esperado {id_servico_inserido}, mas obtido {servico_db.id}" 
        assert servico_db.nome == servico_teste.nome, f"Nome do servico inserido deveria ser igual a '{servico_teste.nome}', mas foi obtido '{servico_db.nome}'"
     
    def test_get_by_id(self, test_db):
        # Arrange
        servico_repo.create_table()
        servico_teste = Servico(0, "Test Servico")
        id_servico_inserido = servico_repo.insert(servico_teste)
        # Act
        servico_db = servico_repo.get_by_id(id_servico_inserido)
        # Assert
        assert servico_db is not None, "servico não deveria ser None após inserção"
        assert servico_db.id == id_servico_inserido, f"ID esperado {id_servico_inserido}, mas obtido {servico_db.id}" 
        assert servico_db.nome == servico_teste.nome, f"Nome do servico inserido deveria ser igual a '{servico_teste.nome}', mas foi obtido '{servico_db.nome}'"   
        
    def test_get_all_paged(self, test_db):
        # Arrange
        servico_repo.create_table()
        servico_teste1 = Servico(0, "Test Servico 1")
        servico_teste2 = Servico(0, "Test Servico 2")
        servico_repo.insert(servico_teste1)
        servico_repo.insert(servico_teste2)
        # Act
        servico = servico_repo.get_all_paged(page_number=1, page_size=10)
        # Assert
        assert len(servico) == 2, "Deveria retornar dois Serviços"
        assert servico[0].nome == servico_teste1.nome, f"Primeiro Servico deveria ser '{servico_teste1.nome}'"
        assert servico[0].id == 1, "ID do primeiro Serviço deveria ser 1"
        assert servico[1].nome == servico_teste2.nome, f"Segundo Serviço deveria ser '{servico_teste2.nome}'"
        assert servico[1].id == 2, "ID do segundo Serviço deveria ser 2"
        
    def test_search_paged(self, test_db):
        # Arrange
        servico_repo.create_table()
        servico_teste1 = Servico(0, "Test Servico 1")
        servico_teste2 = Servico(0, "Test Servico 2")
        servico_repo.insert(servico_teste1)
        servico_repo.insert(servico_teste2)
        # Act
        servico = servico_repo.search_paged(termo="Test", page_number=1, page_size=10)
        # Assert
        assert len(servico) == 2, "Deveria retornar dois Serviços"
        assert servico[0].nome == servico_teste1.nome, f"Primeiro Servico deveria ser '{servico_teste1.nome}'"
        assert servico[0].id == 1, "ID do primeiro Serviço deveria ser 1"
        assert servico[1].nome == servico_teste2.nome, f"Segundo Serviço deveria ser '{servico_teste2.nome}'"
        assert servico[1].id == 2, "ID do segundo Serviço deveria ser 2"
   
    def test_count_servico(self, test_db):
        # Arrange
        servico_repo.create_table()
        servico_teste1 =  Servico(0, "Test Servico")
        servico_repo.insert(servico_teste1)
        # Act
        count = servico_repo.count()
        # Assert
        assert count == 1, "Contagem de servico deveria ser igual a 1"
    
    def test_get_all_servico(self, test_db):
        # Arrange
        servico_repo.create_table()
        servico_teste1 = Servico(0, "Test Servico 1")
        servico_teste2 = Servico(0, "Test Servico 2")
        servico_repo.insert(servico_teste1)
        servico_repo.insert(servico_teste2)
        # Act
        servico = servico_repo.get_all()
        # Assert
        assert len(servico) == 2, "Deveria retornar dois Serviços"
        assert servico[0].nome == servico_teste1.nome, f"Primeiro Servico deveria ser '{servico_teste1.nome}'"
        assert servico[0].id == 1, "ID do primeiro Serviço deveria ser 1"
        assert servico[1].nome == servico_teste2.nome, f"Segundo Serviço deveria ser '{servico_teste2.nome}'"
        assert servico[1].id == 2, "ID do segundo Serviço deveria ser 2"
        
    def test_update_servico(self, test_db):
        # Arrange
        servico_repo.create_table()
        servico_teste = Servico(0, "Test Servico")
        id_servico_inserido = servico_repo.insert(servico_teste)
        servico_inserida = servico_repo.get_by_id(id_servico_inserido)
        # Act
        servico_inserida.nome = novo_nome = "Updated Servico"
        resultado = servico_repo.update(servico_inserida)
        # Assert
        assert resultado == True, "Atualização do serviço deveria retornar True"
        servico_db = servico_repo.get_by_id(id_servico_inserido)
        assert servico_db.nome == novo_nome, f"Nome do servico atualizado deveria ser '{novo_nome}'"
    
    def test_delete_servico(self, test_db):
        # Arrange
        servico_repo.create_table()
        servico_teste = Servico(0, "Test Servico")
        id_servico_inserido = servico_repo.insert(servico_teste)
        # Act
        resultado = servico_repo.delete(id_servico_inserido)
        # Assert
        assert resultado == True, "Deleção do servico deveria retornar True"
        servico_db = servico_repo.get_by_id(id_servico_inserido)
        assert servico_db is None, "servico deveria ser None após deleção"
        