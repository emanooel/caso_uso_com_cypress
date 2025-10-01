from data.cidade.cidade_model import Cidade
from data.musico.musico_model import Musico
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo

class TestMusicoRepo:
    def test_create_table_musico(self, test_db):
        resultado = musico_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"
    
    def test_insert_musico(self, test_db):
        # Arrange
        musico_teste = self._montar_musico1()
        # Act
        id_musico_inserido = musico_repo.insert(musico_teste)
        # Assert
        musico_db = musico_repo.get_by_id(id_musico_inserido)
        self._assert_musico(esperado=musico_teste, obtido=musico_db)

    def test_get_by_id(self, test_db):
        # Arrange
        musico_teste = self._montar_musico1()
        id_musico_inserido = musico_repo.insert(musico_teste)
        # Act
        musico_db = musico_repo.get_by_id(id_musico_inserido)
        # Assert
        self._assert_musico(esperado=musico_teste, obtido=musico_db)
       
    def test_get_all_paged(self, test_db):
        # Arrange
        musico_teste1 = self._montar_musico1()
        musico_teste2 = self._montar_musico2()
        musico_repo.insert(musico_teste1)
        musico_repo.insert(musico_teste2)
        musicos_esperados = [musico_teste1, musico_teste2]
        # Act
        musicos = musico_repo.get_all_paged(page_number=1, page_size=10)
        # Assert
        assert (resultado := len(musicos)) == 2, f"Deveria retornar 2 Musicos, mas retornou {resultado}"
        for i in range(resultado):
            musico_db = musicos[i]
            musico = musicos_esperados[i]
            self._assert_musico(esperado=musico, obtido=musico_db)

    def test_search_paged(self, test_db):
        # Arrange
        musico_teste1 = self._montar_musico1()
        musico_teste2 = self._montar_musico2()
        musico_repo.insert(musico_teste1)
        musico_repo.insert(musico_teste2)
        musicos_esperados = [musico_teste1, musico_teste2]
        # Act
        musicos = musico_repo.search_paged(termo="Usuário", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(musicos)) == 2, f"Deveria retornar 2 Musicos, mas retornou {resultado}"
        for i in range(resultado):
            musico_db = musicos[i]
            musico = musicos_esperados[i]
            self._assert_musico(esperado=musico, obtido=musico_db)
        
    def test_count(self, test_db):
        # Arrange
        musico_teste1 = self._montar_musico1()
        musico_teste2 = self._montar_musico2()
        musico_repo.insert(musico_teste1)
        musico_repo.insert(musico_teste2)
        # Act
        count = musico_repo.count()
        # Assert
        assert count == 2, "Contagem de Musicos deveria ser igual a 2"

    def test_get_all(self, test_db):
        # Arrange
        musico_teste1 = self._montar_musico1()
        musico_teste2 = self._montar_musico2()
        musico_repo.insert(musico_teste1)
        musico_repo.insert(musico_teste2)
        musicos_esperados = [musico_teste1, musico_teste2]
        # Act
        musicos = musico_repo.get_all()
        # Assert
        assert (resultado := len(musicos)) == 2, f"Deveria retornar 2 Musicos, mas retornou {resultado}"
        for i in range(resultado):
            musico_db = musicos[i]
            musico = musicos_esperados[i]
            self._assert_musico(esperado=musico, obtido=musico_db)

    def test_update_musico(self, test_db):
        # Arrange
        musico_teste = self._montar_musico1()
        id_musico_inserido = musico_repo.insert(musico_teste)
        musico_db = musico_repo.get_by_id(id_musico_inserido)
        musico_teste.experiencia = "Updated experiencia"
        # Act
        resultado = musico_repo.update(musico_teste)
        musico_db = musico_repo.get_by_id(id_musico_inserido)
        # Assert
        assert resultado == True, "Atualização da Musico deveria retornar True"
        assert musico_db.id.id == musico_teste.id, "ID do usuário da Musico atualizada deveria ser igual ao ID do usuário inserido"
        assert musico_db.experiencia == "Updated experiencia", "Experiência da Musico atualizada deveria ser 'Updated experiencia'"
        assert musico_db.id.data_nascimento == "2000-01-01", "Data de nascimento do Musico buscado deveria ser '2000-01-01'"
    
    def test_delete_musico(self, test_db):
        # Arrange
        id_musico_inserido = musico_repo.insert(self._montar_musico1())
        # Act
        resultado = musico_repo.delete(id_musico_inserido)
        # Assert
        assert resultado == True, "Deleção da Musico deveria retornar True"
        musico_db = musico_repo.get_by_id(id_musico_inserido)
        assert musico_db is None, "Musico não deveria existir após deleção"
        
    def _montar_musico1(self):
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
        musico_repo.create_table()
        musico_teste = Musico(
            id=id_usuario_inserido,
            experiencia="experiencia 1"
        )
        
        return musico_teste

    def _montar_musico2(self):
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
            nome="Usuário 2",
            sobrenome="Souza 2",
            nome_usuario="usuario_teste2",
            senha="senha456",
            email="teste2@email.com",
            cpf="98765432100",
            telefone="27999999992",
            genero="Feminino",
            logradouro="Rua Teste",
            numero=124,
            bairro="Centro",
            complemento="Apto 2",
            cep="29000001",
            data_nascimento="1992-02-02",
            tipo_usuario="musico",
            foto_perfil=None,
            foto_banner=None,
            descricao=None,
            verificado=False
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste)
        musico_repo.create_table()
        musico_teste2 = Musico(
            id=id_usuario_inserido,
            experiencia="experiencia 2"
        )
 
        return musico_teste2

    def _assert_musico(self, esperado: Musico, obtido: Musico):
        assert obtido is not None, "Musico obtido não deveria ser None"
        assert obtido.id.id == esperado.id, f"ID do usuário da Musico deveria ser {esperado.id}, mas foi {obtido.id.id}"
        assert obtido.experiencia == esperado.experiencia, f"Experiência da Musico deveria ser '{esperado.experiencia}', mas foi '{obtido.experiencia}'"
        