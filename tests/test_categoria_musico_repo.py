import sys
import os
from data.categoria.categoria_model import Categoria
from data.categoria_musico.cm_model import CategoriaMusico
from data.categoria_musico.cm_repo import CategoriaMusicoRepo as cm_repo
from data.categoria.categoria_repo import CategoriaRepo as categoria_repo
from data.cidade.cidade_model import Cidade
from data.musico.musico_model import Musico
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo

class TestCategoriaMusicoRepo:
    def test_create_table_categoria_musico(self, test_db):
        resultado = cm_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"

    def test_insert_categoria_musico(self, test_db):
        # Arrange
        cm = self._montar_cm1()
        # Act
        id_cm = cm_repo.insert(cm)
        cm_db = cm_repo.get_by_id(id_cm)
        
        # Assert
        cm.id = id_cm
        self._assert_cm(esperado=cm, obtido=cm_db)

    def test_get_by_id(self, test_db):
        # Arrange
        cm = self._montar_cm1()
        id_cm = cm_repo.insert(cm)

        # Act
        cm_db = cm_repo.get_by_id(id_cm)
        # Assert
        cm.id = id_cm
        self._assert_cm(esperado=cm, obtido=cm_db)

    def test_get_all_paged(self, test_db):
        # Arrange
        cm1 = self._montar_cm1()
        cm2 = self._montar_cm2()
        id_cm1 = cm_repo.insert(cm1)
        id_cm2 = cm_repo.insert(cm2)
        cm1.id = id_cm1
        cm2.id = id_cm2
        cm_esperados = [cm1, cm2]
        # Act
        cms = cm_repo.get_all_paged(page_number=1, page_size=10)
        # Assert
        assert (resultado := len(cms)) == 2, f"Deveria ter retornado 2 itens, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_cm(esperado=cm_esperados[i], obtido=cms[i])
                
    def test_search_paged(self, test_db):
        # Arrange
        cm1 = self._montar_cm1()
        cm2 = self._montar_cm2()
        id_cm1 = cm_repo.insert(cm1)
        id_cm2 = cm_repo.insert(cm2)
        cm1.id = id_cm1
        cm2.id = id_cm2
        cm_esperados = [cm1, cm2]
        # Act
        cms = cm_repo.search_paged(termo="Categoria", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(cms)) == 2, f"Deveria ter retornado 2 itens, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_cm(esperado=cm_esperados[i], obtido=cms[i])
           
    def test_count(self, test_db):
        # Arrange
        cm1 = self._montar_cm1()
        cm2 = self._montar_cm2()
        cm_repo.insert(cm1)
        cm_repo.insert(cm2)
        
        # Act
        count = cm_repo.count()
        # Assert
        assert count == 2, f"A quantidade deveria ser 2, mas foi retornado {count}"

    def test_get_all(self, test_db):
        # Arrange
        cm1 = self._montar_cm1()
        cm2 = self._montar_cm2()
        id_cm1 = cm_repo.insert(cm1)
        id_cm2 = cm_repo.insert(cm2)
        cm1.id = id_cm1
        cm2.id = id_cm2
        cm_esperados = [cm1, cm2]
        # Act
        cms = cm_repo.get_all()
        # Assert
        assert (resultado := len(cms)) == 2, f"Deveria ter retornado 2 itens, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_cm(esperado=cm_esperados[i], obtido=cms[i])
        
    def test_update_categoria_musico(self, test_db):
        # Arrange
        cm = self._montar_cm1()
        id_cm = cm_repo.insert(cm)

        categoria2 = Categoria(id=0, nome="Categoria 2", descricao="descrição 2")
        id_categoria2 = categoria_repo.insert(categoria2)
    
        cm.id_categoria = id_categoria2
        cm.id = id_cm 
        resultado = cm_repo.update(cm)

        # Assert
        assert resultado == True
        cm_db = cm_repo.get_by_id(id_cm)
        assert cm_db is not None
        assert cm_db.id_categoria.id == id_categoria2
        assert cm_db.id_musico.id.id == cm.id_musico

    def test_delete_categoria_musico(self, test_db):
        # Arrange
        cm = self._montar_cm1()
        
        # Act
        id_cm = cm_repo.insert(cm)
        resultado = cm_repo.delete(id_cm)
        
        # Assert
        assert resultado == True
        cm_db = cm_repo.get_by_id(id_cm)
        assert cm_db is None
        
    def _montar_cm1(self):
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
        id_musico_inserido =musico_repo.insert(musico_teste)
        categoria_repo.create_table()
        categoria_teste = Categoria(
            id=0,
            nome="Categoria 1",
            descricao="Categoria teste"
        )
        id_categoria_inserida = categoria_repo.insert(categoria_teste)
        cm_repo.create_table()
        categoria_musico_teste = CategoriaMusico(
            id=0,
            id_categoria=id_categoria_inserida,
            id_musico=id_musico_inserido
        )
        return categoria_musico_teste
    
    def _montar_cm2(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF 2")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Test Cidade 2", Uf(id_uf_inserida, "Test UF 2"))
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="Usuário 2",
            sobrenome="Silva 2",
            nome_usuario="usuario_teste2",
            senha="senha123",
            email="teste2@email.com",
            cpf="12345678901",
            telefone="27999999992",
            genero="Feminino",
            logradouro="Rua Teste 2",
            numero=456,
            bairro="Centro",
            complemento="Apto 2",
            cep="29000001",
            data_nascimento="2001-02-02",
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
            experiencia="experiencia 2"
        )
        id_musico_inserido = musico_repo.insert(musico_teste)

        categoria_repo.create_table()
        categoria_teste = Categoria(
            id=0,
            nome="Categoria 2",
            descricao="Categoria teste 2"
        )
        id_categoria_inserida = categoria_repo.insert(categoria_teste)
        cm_repo.create_table()
        categoria_musico_teste = CategoriaMusico(
            id=0,
            id_categoria=id_categoria_inserida,
            id_musico=id_musico_inserido
        )

        return categoria_musico_teste

    def _assert_cm(self, esperado: CategoriaMusico, obtido: CategoriaMusico):
        assert obtido is not None, "CategoriaMusico não deveria ser None após inserção"
        assert obtido.id_categoria.id == esperado.id_categoria, (
            f"Id da categoria deveria ser {esperado.id_categoria}, mas foi {obtido.id_categoria.id}"
        )
        assert obtido.id_musico.id.id == esperado.id_musico, (
            f"Id do músico deveria ser {esperado.id_musico}, mas foi {obtido.id_musico.id.id}"
        )
