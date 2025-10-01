from data.uf.uf_repo import UfRepo as uf_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.usuario.usuario_model import Usuario

class TestUsuarioRepo:
    def test_create_table_usuario(self, test_db):
        resultado = usuario_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"
        
    def test_insert_usuario(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        usuario.id = id_usuario
        # Act
        usuario_db = usuario_repo.get_by_id(id_usuario)
        # Assert
        self._assert_usuarios(esperado=usuario, obtido=usuario_db)
        
    def test_get_by_id(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        usuario.id = id_usuario
        # Act
        usuario_db = usuario_repo.get_by_id(id_usuario)
        # Assert
        self._assert_usuarios(esperado=usuario, obtido=usuario_db)

    def test_count_usuario(self, test_db):
        # Arrange
        usuario1 = self._montar_usuario1()
        usuario2 = self._montar_usuario2()
        usuario_repo.insert(usuario1)
        usuario_repo.insert(usuario2)
        # Act
        count = usuario_repo.count()
        # Assert
        assert count == 2, f"Quantidade deveria ser 2, mas foi {count}"
    
    def test_get_all_usuario(self, test_db):
        # Arrange
        usuario1 = self._montar_usuario1()
        usuario2 = self._montar_usuario2()
        id_usuario1 = usuario_repo.insert(usuario1)
        id_usuario2 = usuario_repo.insert(usuario2)
        usuario1.id = id_usuario1
        usuario2.id = id_usuario2
        usuarios_esperados = [usuario1, usuario2]
        # Act
        usuarios = usuario_repo.get_all()
        # Assert
        assert (resultado := len(usuarios)) == 2, f"Quantidade deveria ser 2, mas foi {resultado}"
        for i in range(resultado):
            usuario_db = usuarios[i]
            usuario = usuarios_esperados[i]
            self._assert_usuarios(esperado=usuario, obtido=usuario_db)
        
    def test_update_usuario(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        usuario_db = usuario_repo.get_by_id(id_usuario)
        # Act
        usuario_db.nome = "Usuário Atualizado"
        usuario_db.email = "atualizado@email.com"
        resultado = usuario_repo.update(usuario_db)
        usuario_atualizado = usuario_repo.get_by_id(id_usuario)
        # Assert
        assert resultado == True, "Atualização do usuário deveria retornar True"
        assert usuario_atualizado.nome == "Usuário Atualizado", f"Nome deveria ser 'Usuário Atualizado', mas foi {usuario_atualizado.nome}"
        assert usuario_atualizado.email == "atualizado@email.com", f"Email deveria ser 'atualizado@email.com', mas foi {usuario_atualizado.email}"
    
    def test_delete_usuario(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        # Act
        resultado = usuario_repo.delete(id_usuario)
        # Assert
        assert resultado == True, "Deleção do usuário deveria retornar True"
        usuario_db = usuario_repo.get_by_id(id_usuario)
        assert usuario_db is None, f"Usuário de id {id_usuario} deveria ter sido deletado, mas ainda existe"
        
    def test_get_by_email(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        usuario.id = id_usuario
        # Act
        usuario_db = usuario_repo.get_by_email(usuario.email)
        # Assert
        self._assert_usuarios(esperado=usuario, obtido=usuario_db)

    def test_get_senha_by_email(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        usuario_repo.insert(usuario)
        # Act
        senha = usuario_repo.get_senha_by_email(usuario.email)
        # Assert
        assert senha == usuario.senha, f"Senha deveria ser {usuario.senha}, mas foi {senha}"

    def test_get_by_token(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        usuario_repo.update_token(usuario.email, "token_teste", "2030-01-01")
        # Act
        usuario_db = usuario_repo.get_by_token("token_teste")
        # Assert
        assert usuario_db is not None, "Usuário deveria ser encontrado pelo token"
        assert usuario_db.id == id_usuario, f"Id deveria ser {id_usuario}, mas foi {usuario_db.id}"
        assert usuario_db.email == usuario.email, f"Email deveria ser {usuario.email}, mas foi {usuario_db.email}"

    def test_get_by_nome_usuario(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        usuario.id = id_usuario
        # Act
        usuario_db = usuario_repo.get_by_nome_usuario(usuario.nome_usuario)
        # Assert
        self._assert_usuarios(esperado=usuario, obtido=usuario_db)

    def test_get_by_tipo_usuario(self, test_db):
        # Arrange
        usuario1 = self._montar_usuario1()
        usuario2 = self._montar_usuario2()
        id_usuario1 = usuario_repo.insert(usuario1)
        id_usuario2 = usuario_repo.insert(usuario2)
        usuario1.id = id_usuario1
        usuario2.id = id_usuario2
        usuarios_esperados = [usuario1, usuario2]
        # Act
        usuarios = usuario_repo.get_by_tipo_usuario("musico")
        # Assert
        assert usuarios is not None, "Lista de usuários não deveria ser None"
        assert (resultado := len(usuarios) == 2), f"Deveria retornar 2 usuários, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_usuarios(esperado=usuarios_esperados[i], obtido=usuarios[i])
        
    def test_update_token_and_clear(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        # Act
        resultado = usuario_repo.update_token(usuario.email, "token_teste", "2030-01-01")
        # Assert
        assert resultado is True, "Deveria conseguir atualizar o token"
        usuario_db = usuario_repo.get_by_token("token_teste")
        assert usuario_db is not None, "Usuário deveria ser encontrado com o token"
        # Act
        resultado_clear = usuario_repo.clear_token(id_usuario)
        # Assert
        assert resultado_clear is True, "Deveria conseguir limpar o token"
        usuario_db_clear = usuario_repo.get_by_token("token_teste")
        assert usuario_db_clear is None, f"Usuário de id {id_usuario} não deveria ser encontrado após limpar token"

    def test_update_senha(self, test_db):
        # Arrange
        usuario = self._montar_usuario1()
        id_usuario = usuario_repo.insert(usuario)
        # Act
        resultado = usuario_repo.update_senha(id_usuario, "nova_senha")
        # Assert
        assert resultado is True, "Deveria conseguir atualizar senha"
        senha = usuario_repo.get_senha_by_email(usuario.email)
        assert senha == "nova_senha", f"Senha deveria ser 'nova_senha', mas foi {senha}"

    def test_search_paged_nomecompleto(self, test_db):
        # Arrange
        usuario1 = self._montar_usuario1()
        usuario2 = self._montar_usuario2()
        id_usuario1 = usuario_repo.insert(usuario1)
        id_usuario2 = usuario_repo.insert(usuario2)
        usuario1.id = id_usuario1
        usuario2.id = id_usuario2
        usuarios_esperados = [usuario1, usuario2]
        # Act
        usuarios = usuario_repo.search_paged_nomecompleto("Usuário Silva", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(usuarios)) >= 2, f"Deveria encontrar pelo menos 2 usuários, mas encontrou {resultado}"
        for i in range(resultado):
            self._assert_usuarios(esperado=usuarios_esperados[i], obtido=usuarios[i])

    def test_search_paged_email(self, test_db):
        # Arrange
        usuario1 = self._montar_usuario1()
        usuario2 = self._montar_usuario2()
        id_usuario1 = usuario_repo.insert(usuario1)
        id_usuario2 = usuario_repo.insert(usuario2)
        usuario1.id = id_usuario1
        usuario2.id = id_usuario2
        usuarios_esperados = [usuario1, usuario2]
        # Act
        usuarios = usuario_repo.search_paged_email("teste1", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(usuarios)) == 1, f"Deveria retornar apenas 1 usuário, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_usuarios(esperado=usuarios_esperados[i], obtido=usuarios[i])
    
    def test_get_all_paged_usuario(self, test_db):
        # Arrange
        usuario1 = self._montar_usuario1()
        usuario2 = self._montar_usuario2()
        id_usuario1 = usuario_repo.insert(usuario1)
        id_usuario2 = usuario_repo.insert(usuario2)
        usuario1.id = id_usuario1
        usuario2.id = id_usuario2
        usuarios_esperados = [usuario1, usuario2]
        # Act
        usuarios_paged = usuario_repo.get_all_paged(page_number=1, page_size=1)
        # Assert
        assert (resultado := len(usuarios_paged)) == 1, f"Deveria retornar apenas 1 usuário, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_usuarios(esperado=usuarios_esperados[i], obtido=usuarios_paged[i])

    def test_search_paged_usuario(self, test_db):
        # Arrange
        usuario1 = self._montar_usuario1()
        usuario2 = self._montar_usuario2()
        id_usuario1 = usuario_repo.insert(usuario1)
        id_usuario2 = usuario_repo.insert(usuario2)
        usuario1.id = id_usuario1
        usuario2.id = id_usuario2
        usuarios_esperados = [usuario1, usuario2]
        # Act
        usuarios_search = usuario_repo.search_paged_nome("Usuário", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(usuarios_search)) == 2, f"Busca deveria retornar 2 usuários, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_usuarios(esperado=usuarios_esperados[i], obtido=usuarios_search[i])
        usuarios_search_none = usuario_repo.search_paged_nome("Inexistente", page_number=1, page_size=10)
        assert (resultado_none := len(usuarios_search_none)) == 0, f"Busca deveria retornar 0 usuários, mas retornou {resultado_none}"

    def _montar_usuario1(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Test Cidade", Uf(id_uf_inserida, "Test UF"))
        id_cidade = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        return Usuario(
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
            verificado=False,
            data_cadastro='2025-09-24'
        )

    def _montar_usuario2(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Cidade 2", Uf(id_uf_inserida, "Test UF"))
        id_cidade = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        return Usuario(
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
            data_cadastro='2025-09-24'
        )

    def _assert_usuarios(self, esperado: Usuario, obtido: Usuario):
        assert obtido is not None, "Usuário obtido não deveria ser None"
        assert esperado.id == obtido.id, f"ID esperado {esperado.id}, mas obtido {obtido.id}"
        assert esperado.nome == obtido.nome, f"Nome esperado '{esperado.nome}', mas obtido '{obtido.nome}'"
        assert esperado.sobrenome == obtido.sobrenome, f"Sobrenome esperado '{esperado.sobrenome}', mas obtido '{obtido.sobrenome}'"
        assert esperado.nome_usuario == obtido.nome_usuario, f"Nome de usuário esperado '{esperado.nome_usuario}', mas obtido '{obtido.nome_usuario}'"
        assert esperado.email == obtido.email, f"Email esperado '{esperado.email}', mas obtido '{obtido.email}'"
        assert esperado.senha == obtido.senha, f"Senha esperada '{esperado.senha}', mas obtida '{obtido.senha}'"
        assert esperado.cpf == obtido.cpf, f"CPF esperado '{esperado.cpf}', mas obtido '{obtido.cpf}'"
        assert esperado.telefone == obtido.telefone, f"Telefone esperado '{esperado.telefone}', mas obtido '{obtido.telefone}'"
        assert esperado.genero == obtido.genero, f"Gênero esperado '{esperado.genero}', mas obtido '{obtido.genero}'"
        assert esperado.logradouro == obtido.logradouro, f"Logradouro esperado '{esperado.logradouro}', mas obtido '{obtido.logradouro}'"
        assert esperado.numero == obtido.numero, f"Número esperado '{esperado.numero}', mas obtido '{obtido.numero}'"
        assert esperado.bairro == obtido.bairro, f"Bairro esperado '{esperado.bairro}', mas obtido '{obtido.bairro}'"
        assert esperado.complemento == obtido.complemento, f"Complemento esperado '{esperado.complemento}', mas obtido '{obtido.complemento}'"
        assert esperado.cep == obtido.cep, f"CEP esperado '{esperado.cep}', mas obtido '{obtido.cep}'"
        assert esperado.data_nascimento == obtido.data_nascimento, f"Data de nascimento esperada '{esperado.data_nascimento}', mas obtida '{obtido.data_nascimento}'"
        assert esperado.tipo_usuario == obtido.tipo_usuario, f"Tipo de usuário esperado '{esperado.tipo_usuario}', mas obtido '{obtido.tipo_usuario}'"
        assert esperado.foto_perfil == obtido.foto_perfil, f"Foto de perfil esperada '{esperado.foto_perfil}', mas obtida '{obtido.foto_perfil}'"
        assert esperado.foto_banner == obtido.foto_banner, f"Foto banner esperada '{esperado.foto_banner}', mas obtida '{obtido.foto_banner}'"
        assert esperado.descricao == obtido.descricao, f"Descrição esperada '{esperado.descricao}', mas obtida '{obtido.descricao}'"
        assert esperado.verificado == obtido.verificado, f"Verificado esperado '{esperado.verificado}', mas obtido '{obtido.verificado}'"
        assert esperado.id_cidade == obtido.id_cidade.id, f"ID da cidade esperado '{esperado.id_cidade}', mas obtido '{obtido.id_cidade}'"

        
        