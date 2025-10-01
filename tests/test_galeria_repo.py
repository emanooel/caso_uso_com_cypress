from datetime import date
from data.cidade.cidade_model import Cidade
from data.galeria.galeria_model import Galeria
from data.galeria.galeria_repo import GaleriaRepo as galeria_repo
from data.musico.musico_model import Musico
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo

class TestGaleriaRepo:
    def test_create_table_galeria(self, test_db):  
        resultado = galeria_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"

    def test_insert_galeria(self, test_db):
        # Arrange
        galeria = self._montar_galeria1()
        # Act 
        id_galeria = galeria_repo.insert(galeria)
        # Arrange
        galeria.id = id_galeria
        galeria_db = galeria_repo.get_by_id(id_galeria)
        self._assert_galerias(esperado=galeria, obtido=galeria_db)

    def test_get_by_id(self, test_db):
        # Arrange
        galeria = self._montar_galeria1()
        id_galeria = galeria_repo.insert(galeria)
        galeria.id = id_galeria
        # Act
        galeria_db = galeria_repo.get_by_id(id_galeria)
        # Assert
        self._assert_galerias(esperado=galeria, obtido=galeria_db)

    def test_get_all_paged(self, test_db):
        # Arrange
        galeria1 = self._montar_galeria1()
        galeria2 = self._montar_galeria2()
        id_galeria1 = galeria_repo.insert(galeria1)
        id_galeria2 = galeria_repo.insert(galeria2)
        galeria1.id = id_galeria1
        galeria2.id = id_galeria2
        galerias_esperadas = [galeria1, galeria2]
        # Act
        galerias = galeria_repo.get_all_paged(page_number=1, page_size=10)
        # Assert
        assert (resultado := len(galerias)) == 2, "Deveria retornar duas galerias"
        for i in range(resultado):
            self._assert_galerias(esperado=galerias_esperadas[i], obtido=galerias[i])

    def test_search_paged(self, test_db):
        # Arrange
        galeria1 = self._montar_galeria1()
        galeria2 = self._montar_galeria2()
        id_galeria1 = galeria_repo.insert(galeria1)
        id_galeria2 = galeria_repo.insert(galeria2)
        galeria1.id = id_galeria1
        galeria2.id = id_galeria2
        galerias_esperadas = [galeria1, galeria2]
        # Act
        galerias = galeria_repo.search_paged(termo="Galeria", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(galerias)) == 2, "Deveria retornar duas galerias"
        for i in range(resultado):
            self._assert_galerias(esperado=galerias_esperadas[i], obtido=galerias[i])

    def test_count(self, test_db):
        # Arrange
        galeria1 = self._montar_galeria1()
        galeria2 = self._montar_galeria2()
        galeria_repo.insert(galeria1)
        galeria_repo.insert(galeria2)
        # Act
        count = galeria_repo.count()
        # Assert
        assert count == 2, "Contagem de galerias deveria ser igual a 2"

    def test_get_all(self, test_db):
        # Arrange
        galeria1 = self._montar_galeria1()
        galeria2 = self._montar_galeria2()
        id_galeria1 = galeria_repo.insert(galeria1)
        id_galeria2 = galeria_repo.insert(galeria2)
        galeria1.id = id_galeria1
        galeria2.id = id_galeria2
        galerias_esperadas = [galeria1, galeria2]
        # Act
        galerias = galeria_repo.get_all()
        # Assert
        assert (resultado := len(galerias)) == 2, "Deveria retornar duas galerias"
        for i in range(resultado):
            self._assert_galerias(esperado=galerias_esperadas[i], obtido=galerias[i])
      
    def test_get_by_id_musico(self, test_db):
        # Arrange
        galeria = self._montar_galeria1()
        id_galeria = galeria_repo.insert(galeria)
        galeria.id = id_galeria
        # Act
        galerias_db = galeria_repo.get_by_id_musico(galeria.id_musico)
        # Assert
        self._assert_galerias(esperado=galeria, obtido=galerias_db[0])

    def test_update_galeria(self, test_db):
        # Arrange
        galeria = self._montar_galeria1()
        id_galeria = galeria_repo.insert(galeria)
        # Act  
        galeria.nome = "Galeria Atualizada"
        galeria.descricao = "Descrição atualizada"
        galeria.id = id_galeria
        resultado = galeria_repo.update(galeria)
        galeria_db = galeria_repo.get_by_id(id_galeria)
        # Assert
        assert resultado == True, "Atualização da galeria deveria retornar True"
        assert galeria_db.nome == "Galeria Atualizada"
        assert galeria_db.descricao == "Descrição atualizada"

    def test_delete_galeria(self, test_db):
        # Arrange
        galeria = self._montar_galeria1()
        id_galeria = galeria_repo.insert(galeria)
        # Act
        resultado = galeria_repo.delete(id_galeria)
        # Assert
        assert resultado == True, "Deleção da galeria deveria retornar True"
        galeria_db = galeria_repo.get_by_id(id_galeria)
        assert galeria_db is None, "Galeria não deveria existir após deleção"
        
    def _montar_galeria1(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Test Cidade", Uf(id_uf_inserida, "Test UF"))
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="Usuário 1",
            sobrenome="Silva 1",
            nome_usuario="usuario_teste1",
            senha="senha123",
            email="teste1@email.com",
            cpf="12345678900",
            telefone="27999999991",
            genero="Masculino",
            logradouro="Rua Teste",
            numero=123,
            bairro="Centro",
            complemento="Apto 1",
            cep="29000000",
            data_nascimento="2000-01-01",
            tipo_usuario="musico",
            foto_perfil=None,
            foto_banner=None,
            descricao=None,
            verificado=False
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste)
        musico_teste = Musico(
            id=id_usuario_inserido,
            experiencia="experiencia 1"
        )
        musico_repo.create_table()
        id_musico = musico_repo.insert(musico_teste)
        galeria = Galeria(id=None, id_musico=id_musico, nome="Galeria Teste", descricao="Descrição teste", data_criacao="2022-02-02")
        galeria_repo.create_table()
        return galeria
    
    def _montar_galeria2(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Cidade 2", Uf(id_uf_inserida, "Test UF"))
        id_cidade = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        usuario_teste2 = Usuario(
            id=0,
            id_cidade=id_cidade,
            nome="Usuário 2",
            sobrenome="Silva 2",
            nome_usuario="usuario_teste2",
            senha="senha123",
            email="teste2@email.com",
            cpf="12345678901",  
            telefone="27999999998",  
            genero="Masculino",
            logradouro="Rua Teste 2",
            numero=456,
            bairro="Centro 2",
            complemento="Casa 2",
            cep="29000001",
            data_nascimento="1999-05-10",
            tipo_usuario="musico",
            foto_perfil=None,
            foto_banner=None,
            descricao=None,
            verificado=False,
            data_cadastro=date.today()
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste2)
        musico_teste = Musico(
            id=id_usuario_inserido,
            experiencia="experiencia 1"
        )
        musico_repo.create_table()
        id_musico = musico_repo.insert(musico_teste)
        galeria = Galeria(id=None, id_musico=id_musico, nome="Galeria Teste 2", descricao="Descrição teste 2", data_criacao="2022-02-02")
        galeria_repo.create_table()
        return galeria
    
    def _assert_galerias(self, esperado: Galeria, obtido: Galeria):
        assert obtido is not None, "Galeria não deveria ser None após inserção"
        assert obtido.id == esperado.id, f"ID da galeria deveria ser {esperado.id}, mas foi {obtido.id}"
        assert obtido.id_musico.id.id == esperado.id_musico, (
            f"ID do músico deveria ser {esperado.id_musico}, mas foi {obtido.id_musico.id.id}"
        )
        assert obtido.nome == esperado.nome, (
            f"Nome da galeria deveria ser '{esperado.nome}', mas foi '{obtido.nome}'"
        )
        assert obtido.descricao == esperado.descricao, (
            f"Descrição da galeria deveria ser '{esperado.descricao}', mas foi '{obtido.descricao}'"
        )
