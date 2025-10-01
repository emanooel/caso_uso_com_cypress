from datetime import date
import os
from data.cidade.cidade_model import Cidade
from data.foto.foto_repo import FotoRepo as foto_repo
from data.galeria.galeria_repo import GaleriaRepo as galeria_repo
from data.galeria.galeria_model import Galeria
from data.foto.foto_model import Foto
from data.musico.musico_model import Musico
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo


class TestFotoRepo:
    def test_create_table_foto(self, test_db):
        resultado = foto_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"

    def test_insert_foto(self, test_db):
        # Arrange
        foto = self._montar_foto1()
        # Act
        id_foto = foto_repo.insert(foto)
        # Assert
        assert id_foto is not None, "ID da foto inserida não deveria ser None"
        foto_db = foto_repo.get_by_id(id_foto)
        print(foto_db)
        foto.data_upload = foto_db.data_upload
        foto.id = id_foto
        self._assert_fotos(esperado=foto, obtido=foto_db)

    def test_get_by_id(self, test_db):
        # Arrange
        foto = self._montar_foto1()
        id_foto = foto_repo.insert(foto)
        foto.id = id_foto
        # Act
        foto_db = foto_repo.get_by_id(id_foto)
        # Assert
        foto.data_upload = foto_db.data_upload
        self._assert_fotos(esperado=foto, obtido=foto_db)

    def test_get_all(self, test_db):
        # Arrange
        foto1 = self._montar_foto1()
        foto2 = self._montar_foto2()
        id_foto1 = foto_repo.insert(foto1)
        id_foto2 = foto_repo.insert(foto2)
        foto1.id = id_foto1
        foto2.id = id_foto2
        fotos_esperadas = [foto1, foto2]
        # Act
        fotos = foto_repo.get_all()
        # Assert
        assert (resultado := len(fotos)) == 2, "Deveria retornar duas fotos"
        for i in range(resultado):
            fotos_esperadas[i].data_upload = fotos[i].data_upload
            self._assert_fotos(esperado=fotos_esperadas[i], obtido=fotos[i])

    def test_count(self, test_db):
        # Arrange
        foto1 = self._montar_foto1()
        foto2 = self._montar_foto2()
        foto_repo.insert(foto1)
        foto_repo.insert(foto2)
        # Act
        count = foto_repo.count()
        # Assert
        assert count == 2, "Contagem de fotos deveria ser igual a 2"

    def test_count_foto_galeria(self, test_db):
        # Arrange
        foto1 = self._montar_foto1()
        foto2 = self._montar_foto2()
        foto_repo.insert(foto1)
        foto_repo.insert(foto2)
        # Act
        count = foto_repo.count_by_galeria(id_galeria=foto1.id_galeria)
        # Assert
        assert count == 1, "Contagem de fotos deveria ser igual a 1"

    def test_update_foto(self, test_db):
        # Arrange
        foto = self._montar_foto1()
        id_foto = foto_repo.insert(foto)
        foto.url = url_nova = "http://url.com/foto-atualizada.jpg"
        foto.descricao = descricao_nova = "Foto atualizada"
        foto.id = id_foto
        # Act
        resultado = foto_repo.update(foto)
        # Assert
        assert resultado == True, "Atualização da foto deveria retornar True"
        foto_db = foto_repo.get_by_id(id_foto)
        assert (
            foto_db.url == url_nova
        ), f"URL da foto deveria ser {url_nova} e não {foto_db.url}"
        assert (
            foto_db.descricao == descricao_nova
        ), f"Descrição da foto deveria ser {descricao_nova} e não {foto_db.descricao}"

    def test_update_aprovacao(self, test_db):
        # Arrange
        foto = self._montar_foto1()
        id_foto = foto_repo.insert(foto)
        foto_db = foto_repo.get_by_id(id_foto)
        # Act
        foto_db.is_foto_aprovada = estado_aprovacao = True
        atualizacao = foto_repo.update_aprovacao(foto_db)
        # Assert
        foto_db = foto_repo.get_by_id(id_foto)
        assert atualizacao == True, "Atualização deveria ser True"
        assert foto_db.is_foto_aprovada == estado_aprovacao, f"Aprovação de foto deveria ser {estado_aprovacao}, mas é {foto_db.is_foto_aprovada}"
        
    def test_get_aprovadas_by_galeria(self, test_db):
        # Arrange
        foto1 = self._montar_foto1()
        foto2 = self._montar_foto2()
        id_foto1 = foto_repo.insert(foto1)
        id_foto2 = foto_repo.insert(foto2)
        foto_db = foto_repo.get_by_id(id_foto1)
        foto_db.is_foto_aprovada = True
        foto_repo.update_aprovacao(foto_db)
        # Act
        aprovadas = foto_repo.get_aprovadas_by_id_galeria(foto_db.id_galeria.id)
        # Assert
        assert len(aprovadas) == 1, "Deveria retornar apenas 1 foto aprovada"
        
    def test_get_desaprovadas_by_galeria(self, test_db):
        # Arrange
        foto = self._montar_foto1()
        foto_repo.insert(foto)
        # Act
        desaprovadas = foto_repo.get_desaprovadas_by_id_galeria(foto.id_galeria)
        # Assert
        assert len(desaprovadas) == 1, "Deveria retornar apenas 1 foto desaprovada"

    def test_get_desaprovadas(self, test_db):
        # Arrange
        foto1 = self._montar_foto1()
        foto2 = self._montar_foto2()
        foto_repo.insert(foto1)
        foto_repo.insert(foto2)
        # Act
        desaprovadas = foto_repo.get_desaprovadas()
        # Assert
        assert desaprovadas, "Retorno não deveria ser None"
        assert len(desaprovadas) == 2, "Deveria retornar 2 fotos desaprovadas"

    def test_delete_foto(self, test_db):
        # Arrange
        foto = self._montar_foto1()
        id_foto = foto_repo.insert(foto)
        # Act
        resultado = foto_repo.delete(id_foto)
        # Assert
        assert resultado == True, "Deleção da foto deveria retornar True"
        foto_db = foto_repo.get_by_id(id_foto)
        assert foto_db is None, "Foto não deveria existir após deleção"

    def _montar_foto1(self):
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
            verificado=False,
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste)
        musico_teste = Musico(id=id_usuario_inserido, experiencia="experiencia 1")
        musico_repo.create_table()
        id_musico = musico_repo.insert(musico_teste)
        galeria = Galeria(
            id=0,
            id_musico=id_musico,
            nome="Galeria Teste",
            descricao="Descrição teste",
            data_criacao="2022-02-03"
        )
        galeria_repo.create_table()
        id_galeria = galeria_repo.insert(galeria)
        foto = Foto(
            id=0,
            id_galeria=id_galeria,
            url="/static/img/uploads/usuarios/1",
            descricao="descrição teste",
            is_foto_aprovada=False,
            data_upload=None,
        )
        foto_repo.create_table()
        return foto

    def _montar_foto2(self, aprovada=True):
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
            data_cadastro=date.today(),
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste2)
        musico_teste = Musico(id=id_usuario_inserido, experiencia="experiencia 1")
        musico_repo.create_table()
        id_musico = musico_repo.insert(musico_teste)
        galeria = Galeria(
            id=0,
            id_musico=id_musico,
            nome="Galeria Teste 2",
            descricao="Descrição teste 2",
            data_criacao="2022-02-02"
        )
        galeria_repo.create_table()
        id_galeria = galeria_repo.insert(galeria)
        foto = Foto(
            id=0,
            id_galeria=id_galeria,
            url="/static/img/uploads/usuarios/2",
            descricao="descrição teste 2",
            is_foto_aprovada=False,
            data_upload=None
        )
        return foto

    def _assert_fotos(self, esperado: Foto, obtido: Foto):
        assert obtido is not None, "Foto não deveria ser None após a operação"
        assert (
            obtido.id == esperado.id
        ), f"ID da foto deveria ser {esperado.id}, mas foi {obtido.id}"
        assert (
            obtido.id_galeria.id == esperado.id_galeria
        ), f"ID da galeria deveria ser {esperado.id_galeria}, mas foi {obtido.id_galeria}"
        assert (
            obtido.url == esperado.url
        ), f"URL da foto deveria ser {esperado.url}, mas foi {obtido.url}"
        assert (
            obtido.descricao == esperado.descricao
        ), f"Descrição da foto deveria ser {esperado.descricao}, mas foi {obtido.descricao}"
        assert (
            obtido.is_foto_aprovada == esperado.is_foto_aprovada
        ), f"Aprovação da foto deveria ser {esperado.is_foto_aprovada}, mas foi {obtido.is_foto_aprovada}"
        assert (
            obtido.data_upload == esperado.data_upload
        ), f"Data de upload deveria ser {esperado.data_upload}, mas foi {obtido.data_upload}"
