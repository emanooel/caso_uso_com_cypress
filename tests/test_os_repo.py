from data.cidade.cidade_model import Cidade
from data.musico.musico_model import Musico
from data.oferta_servico.os_model import OfertaServico
from data.oferta_servico.os_repo import OfertaServicoRepo as oferta_servico_repo
from data.servico.servico_model import Servico
from data.servico.servico_repo import ServicoRepo as servico_repo
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo

class TestOfertaServicoRepo:
    def test_create_table_oferta_servico(self, test_db):
        resultado = oferta_servico_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"

    def test_insert_oferta_servico(self, test_db):
        # Arrange
        os = self.montar_os1()
        # Act
        id_os = oferta_servico_repo.insert(os)
        os_db = oferta_servico_repo.get_by_id(id_os)
        # Assert
        assert id_os is not None, "ID da oferta_servico inserida não deveria ser None"
        assert os_db is not None, "O ID da oferta de serviço deveria existir"
        assert os_db.id == id_os, f"O ID inserido deveria ser {id_os}, mas é {os_db.id}"
        assert os_db.id_musico.id.id == os.id_musico, f"O ID do músico inserido deveria ser {id_os}, mas é {os_db.id_musico.id.id}"
        assert os_db.id_servico.id == os.id_servico, f"O ID do serviço inserido deveria ser {os.id_servico}, mas é {os_db.id_servico.id}"

    def test_get_by_id(self, test_db):
        # Arrange
        os = self.montar_os1()
        id_os = oferta_servico_repo.insert(os)

        # Act
        os_db = oferta_servico_repo.get_by_id(id_os)
        # Assert
        assert os_db is not None, "OfertaServico não deveria ser None ao buscar por ID"
        
    def test_get_all_paged(self, test_db):
        # Arrange
        os1 = self.montar_os1()
        os2 = self.montar_os2()
        
        id_os1 = oferta_servico_repo.insert(os1)
        id_os2 = oferta_servico_repo.insert(os2)
        
        # Act
        oss = oferta_servico_repo.get_all_paged(page_number=1, page_size=10)
        # Assert
        assert len(oss) == 2, "Deveria retornar duas ofertas_servico"
        assert oss[0].id == id_os1, f"ID deveria ser {id_os1}, mas retornou {oss[0].id} "
        assert oss[0].id_servico.id == os1.id_servico, f"ID do serviço deveria ser {os1.id_servico}, mas retornou {oss[0].id_servico.id} "
        assert oss[0].id_musico.id.id == os1.id_musico,  f"ID do músico deveria ser {os1.id_musico}, mas retornou {oss[0].id_musico.id.id} "
        assert oss[1].id == id_os2, f"ID deveria ser {id_os1}, mas retornou {oss[0].id} "
        assert oss[1].id_servico.id == os2.id_servico, f"ID do serviço deveria ser {os1.id_servico}, mas retornou {oss[0].id_servico.id} "
        assert oss[1].id_musico.id.id == os2.id_musico, f"ID do músico deveria ser {os1.id_musico}, mas retornou {oss[0].id_musico.id.id} "
    
    def test_search_paged(self, test_db):
        # Arrange
        os1 = self.montar_os1()
        os2 = self.montar_os2()
        oferta_servico_repo.insert(os1)
        oferta_servico_repo.insert(os2)
        
        # Act
        oss = oferta_servico_repo.search_paged(termo="Serviço", page_number=1, page_size=10)
        # Assert
        assert len(oss) == 2, "Deveria retornar duas ofertas_servico"

    def test_count(self, test_db):
        # Arrange
        os1 = self.montar_os1()
        os2 = self.montar_os2()
        oferta_servico_repo.insert(os1)
        oferta_servico_repo.insert(os2)
        
        # Act
        count = oferta_servico_repo.count()
        # Assert
        assert count == 2, "Contagem de ofertas_servico deveria ser igual a 2"

    def test_get_all(self, test_db):
        # Arrange
        os1 = self.montar_os1()
        os2 = self.montar_os2()
        id_os1 = oferta_servico_repo.insert(os1)
        id_os2 = oferta_servico_repo.insert(os2)
        
        # Act
        oss = oferta_servico_repo.get_all()
        # Assert
        assert len(oss) == 2, "Deveria retornar duas ofertas_servico"
        assert oss[0].id == id_os1, f"ID deveria ser {id_os1}, mas retornou {oss[0].id} "
        assert oss[0].id_servico.id == os1.id_servico, f"ID do serviço deveria ser {os1.id_servico}, mas retornou {oss[0].id_servico.id} "
        assert oss[0].id_musico.id.id == os1.id_musico,  f"ID do músico deveria ser {os1.id_musico}, mas retornou {oss[0].id_musico.id.id} "
        assert oss[1].id == id_os2, f"ID deveria ser {id_os1}, mas retornou {oss[0].id} "
        assert oss[1].id_servico.id == os2.id_servico, f"ID do serviço deveria ser {os1.id_servico}, mas retornou {oss[0].id_servico.id} "
        assert oss[1].id_musico.id.id == os2.id_musico, f"ID do músico deveria ser {os1.id_musico}, mas retornou {oss[0].id_musico.id.id} "

    def test_update_oferta_servico(self, test_db):
        # Arrange
        os = self.montar_os1()
        id_os = oferta_servico_repo.insert(os)
        
        servico1 = Servico(0, "Servico 2")
        id_servico2 = servico_repo.insert(servico1)
    
        musico2 = self.retonar_musico2()
        id_musico2 = musico_repo.insert(musico2)
        
        # Act
        os.id = id_os
        os.id_musico = id_musico2
        os.id_servico = id_servico2
        resultado = oferta_servico_repo.update(os)

        # Assert
        assert resultado == True, "Atualização da oferta_servico deveria retornar True"
        os_db = oferta_servico_repo.get_by_id(id_os)
        assert os_db is not None, "OfertaServico atualizada deveria existir"
        assert os_db.id_servico.id == id_servico2, "ID do serviço em OfertaServico deveria ser atualizado"
        assert os_db.id_musico.id.id == id_musico2, "ID do músico em OfertaServico deveria ser atualizado"
        
    def test_delete_oferta_servico(self, test_db):
        # Arrange
        os = self.montar_os1()
        id_os = oferta_servico_repo.insert(os)
        # Act
        resultado = oferta_servico_repo.delete(id_os)
        # Assert
        assert resultado == True, "Deleção da oferta_servico deveria retornar True"
        os_db = oferta_servico_repo.get_by_id(id_os)
        assert os_db is None, "OfertaServico não deveria existir após deleção"
        
    def montar_os1(self):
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
        id_musico_inserido = musico_repo.insert(musico_teste)
        
        servico_repo.create_table()
        servico_teste = Servico(0, "Serviço Teste")
        id_sevico_inserido = servico_repo.insert(servico_teste)
        
        oferta_servico_repo.create_table()
        oferta_servico = OfertaServico(
            id=0,
            id_servico=id_sevico_inserido,
            id_musico=id_musico_inserido
        )
        return oferta_servico
        
    def montar_os2(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "UF Teste 2")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Cidade Teste 2", Uf(id_uf_inserida, "UF Teste 2"))
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="Usuário 2",
            sobrenome="Souza",
            nome_usuario="usuario_teste2",
            senha="senha456",
            email="teste2@email.com",
            cpf="98765432100",
            telefone="27999999992",
            genero="Feminino",
            logradouro="Avenida Central",
            numero=456,
            bairro="Bairro Novo",
            complemento="Casa",
            cep="29100000",
            data_nascimento="1995-05-15",
            tipo_usuario="musico",
            foto_perfil=None,
            foto_banner=None,
            descricao="Músico de teste 2",
            verificado=True
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste)

        musico_repo.create_table()
        musico_teste = Musico(
            id=id_usuario_inserido,
            experiencia="Experiência do músico 2"
        )
        id_musico_inserido = musico_repo.insert(musico_teste)

        servico_repo.create_table()
        servico_teste = Servico(0, "Serviço Teste 2")
        id_servico_inserido = servico_repo.insert(servico_teste)

        oferta_servico_repo.create_table()
        oferta_servico = OfertaServico(
            id=0,
            id_servico=id_servico_inserido,
            id_musico=id_musico_inserido
        )
        return oferta_servico

    def retonar_musico2(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "UF Teste 2")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Cidade Teste 2", Uf(id_uf_inserida, "UF Teste 2"))
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="Usuário 2",
            sobrenome="Souza",
            nome_usuario="usuario_teste2",
            senha="senha456",
            email="teste2@email.com",
            cpf="98765432100",
            telefone="27999999992",
            genero="Feminino",
            logradouro="Avenida Central",
            numero=456,
            bairro="Bairro Novo",
            complemento="Casa",
            cep="29100000",
            data_nascimento="1995-05-15",
            tipo_usuario="musico",
            foto_perfil=None,
            foto_banner=None,
            descricao="Músico de teste 2",
            verificado=True
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste)

        musico_repo.create_table()
        musico_teste = Musico(
            id=id_usuario_inserido,
            experiencia="Experiência do músico 2"
        )
        return musico_teste