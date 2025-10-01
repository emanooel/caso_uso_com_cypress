from data.adm.adm_repo import AdmRepo as adm_repo
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo

class TestAdmRepo:
    def test_create_table_administrador(self, test_db):
        resultado = adm_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"
    
    def test_insert_administrador(self, test_db):
        # Arrange
        adm_teste = self._montar_adm1()
        # Act
        id_adm_inserido = adm_repo.insert(adm_teste)
        # Assert
        assert id_adm_inserido is not None, "ID do Administrador inserido não deveria ser None"
        assert id_adm_inserido == 1, "ID do Administrador inserido deveria ser igual a 1"

    def test_get_by_id(self, test_db):
        # Arrange
        adm_teste = self._montar_adm1()
        id_adm_inserido = adm_repo.insert(adm_teste)
        # Act
        adm_db = adm_repo.get_by_id(id_adm_inserido)
        # Assert
        assert adm_db is not None, "Administrador não deveria ser None ao buscar por ID"
        assert id_adm_inserido == 1, "ID do Administrador inserido deveria ser igual a 1"
    
    def test_get_all(self, test_db):
        # Arrange
        adm_teste1 = self._montar_adm1()
        adm_teste2 = self._montar_adm2()
        adm_repo.insert(adm_teste1)
        adm_repo.insert(adm_teste2)
        # Act
        adms = adm_repo.get_all()
        print(adms)
        # Assert
        assert len(adms) == 2, "Deveria retornar dois Administradores"
        assert adms[0]['id']== 1, "ID do Administrador inserido deveria ser igual a 1"
        assert adms[1]['id'] == 2, "ID do Administrador inserido deveria ser igual a 2"
      
    def test_count(self, test_db):
        # Arrange
        adm_teste1 = self._montar_adm1()
        adm_teste2 = self._montar_adm2()
        adm_repo.insert(adm_teste1)
        adm_repo.insert(adm_teste2)
        # Act
        count = adm_repo.count()
        # Assert
        assert count == 2, "Contagem de Administradores deveria ser igual a 2"


    def test_delete_administrador(self, test_db):
        # Arrange
        adm_teste = self._montar_adm1()
        id_adm = adm_repo.insert(adm_teste)
        # Act
        resultado = adm_repo.delete(id_adm)
        # Assert
        assert resultado == True, "Deleção do Administrador deveria retornar True"
        adm_db = adm_repo.get_by_id(id_adm)
        assert adm_db is None, "Administrador não deveria existir após deleção"
        
    def _montar_adm1(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Test Cidade", Uf(id_uf_inserida, "Test UF"))
        id_cidade = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade,
            nome="Usuário 1",
            sobrenome="Silva 1",
            nome_usuario="usuario_teste1",
            senha="senha123",
            email="teste1@email.com",
            cpf="12345678900",
            telefone="27999999999",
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
        usuario_teste1_id = usuario_repo.insert(usuario_teste)
        adm_repo.create_table()
        return usuario_teste1_id

    def _montar_adm2(self):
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
            cpf="12345678901",  # ✅ CPF diferente do usuário 1
            telefone="27999999998",  # ✅ Telefone diferente também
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
            verificado=False
        )
        usuario_teste2_id = usuario_repo.insert(usuario_teste2)
        adm_repo.create_table()
        return usuario_teste2_id
