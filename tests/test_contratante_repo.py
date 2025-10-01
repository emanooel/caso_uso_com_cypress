from data.uf.uf_repo import UfRepo as uf_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.usuario.usuario_model import Usuario
from data.contratante.contratante_repo import ContratanteRepo as contratante_repo
from data.contratante.contratante_model import Contratante

class TestContratanteRepo:
    def test_create_table_contratante(self, test_db):
        resultado = contratante_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"

    def test_insert_contratante(self, test_db):
        # Arrange
        contratante_teste = self._montar_contratante1()
        # Act
        id_contratante = contratante_repo.insert(contratante_teste)
        # Assert
        contratante_db = contratante_repo.get_by_id(id_contratante)
        assert contratante_db is not None, "Contratante não deveria ser None ao inserir"
        assert contratante_db.id == id_contratante, "ID do contratante deveria ser igual ao do usuário inserido"
        assert contratante_db.nota == 4.5, "Nota do contratante deveria ser 4.5"
        assert contratante_db.numero_contratacoes == 2, "Número de contratações deveria ser 2"

    def test_get_by_id(self, test_db):
        # Arrange
        contratante_teste = self._montar_contratante1()
        id_contratante = contratante_repo.insert(contratante_teste)
        # Act
        contratante_db = contratante_repo.get_by_id(id_contratante)
        # Assert
        assert contratante_db is not None, "Contratante não deveria ser None ao buscar por ID"
        assert contratante_db.id== id_contratante, "ID do contratante deveria ser igual ao do usuário inserido"
        assert contratante_db.nota == 4.5, "Nota do contratante deveria ser 4.5"
        assert contratante_db.numero_contratacoes == 2, "Número de contratações deveria ser 2"

    def test_get_all_paged_contratante(self, test_db):
        contratante1 = self._montar_contratante1()
        contratante2 = self._montar_contratante2()
        contratante_repo.insert(contratante1)
        contratante_repo.insert(contratante2)
        # Act
        contratantes_paged_1 = contratante_repo.get_all_paged(page_number=1, page_size=1)
        contratantes_paged_2 = contratante_repo.get_all_paged(page_number=2, page_size=1)
        # Assert
        assert len(contratantes_paged_1) == 1, "Deveria retornar apenas um contratante na primeira página"
        assert contratantes_paged_1[0].nota == 4.5, "Nota do primeiro contratante paginado deveria ser 4.5"
        assert len(contratantes_paged_2) == 1, "Deveria retornar apenas um contratante na segunda página"
        assert contratantes_paged_2[0].nota == 3.8, "Nota do segundo contratante paginado deveria ser 3.8"

    def test_search_paged_contratante(self, test_db):
        contratante1 = self._montar_contratante1()
        contratante2 = self._montar_contratante2()
        contratante_repo.insert(contratante1)
        contratante_repo.insert(contratante2)
        # Act
        contratantes_search = contratante_repo.search_paged("Usuário 1", page_number=1, page_size=10)
        contratantes_search_none = contratante_repo.search_paged("Inexistente", page_number=1, page_size=10)
        # Assert
        assert len(contratantes_search) == 1,"Busca paginada deveria retornar apenas um contratante"
        self._assert_contratantes(esperado=contratante1, obtido=contratantes_search[0])
        assert len(contratantes_search_none) == 0, "Busca paginada deveria retornar zero contratantes para termo inexistente"

    def test_count_contratante(self, test_db):
        # Arrange
        contratante1 = self._montar_contratante1()
        contratante2 = self._montar_contratante2()
        contratante_repo.insert(contratante1)
        contratante_repo.insert(contratante2)
        # Act
        count = contratante_repo.count()
        # Assert
        assert count == 2, "Contagem de contratantes deveria ser igual a 2"

    def test_get_all_contratante(self, test_db):
        # Arrange
        contratante1 = self._montar_contratante1()
        contratante2 = self._montar_contratante2()
        id_contratante1 = contratante_repo.insert(contratante1)
        id_contratante2 = contratante_repo.insert(contratante2)
        contratante1.id = id_contratante1
        contratante2.id = id_contratante2
        contratantes_esperados = [contratante1, contratante2]
        # Act
        contratantes = contratante_repo.get_all()
        # Assert
        assert (resultado := len(contratantes)) == 2, f"Deveria retornar {resultado} contratantes"
        for i in range(resultado):
            contratante_db = contratantes[i]
            contratante = contratantes_esperados[i]
            self._assert_contratantes(esperado=contratante, obtido=contratante_db)
        
    def test_update_contratante(self, test_db):
        # Arrange
        contratante = self._montar_contratante1()
        id_contratante = contratante_repo.insert(contratante)
        contratante_db = contratante_repo.get_by_id(id_contratante)
        # Act
        contratante_db.nota = 4.8
        contratante_db.numero_contratacoes = 5
        resultado = contratante_repo.update(contratante_db)
        contratante_atualizado = contratante_repo.get_by_id(id_contratante)
        # Assert
        assert resultado == True, "Atualização do contratante deveria retornar True"
        assert contratante_atualizado.nota == 4.8, "Nota do contratante atualizada deveria ser 4.8"
        assert contratante_atualizado.numero_contratacoes == 5, "Número de contratações atualizado deveria ser 5"

    def test_delete_contratante(self, test_db):
        #Arrange
        contratante = self._montar_contratante1()
        id_contratante = contratante_repo.insert(contratante)
        # Act
        resultado = contratante_repo.delete(id_contratante)
        # Assert
        assert resultado == True, "Deleção do contratante deveria retornar True"
        contratante_db = contratante_repo.get_by_id(id_contratante)
        assert contratante_db is None, "Contratante deveria ser None após deleção"
        
    def _montar_contratante1(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF")
        id_uf = uf_repo.insert(uf_teste)

        
        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Test Cidade", Uf(id_uf, "Test UF"))
        id_cidade = cidade_repo.insert(cidade_teste)

        
        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade,
            nome="Usuário 1",
            sobrenome="Contratante",
            nome_usuario="contratante_teste",
            senha="senha123",
            email="contratante@email.com",
            cpf="12345678900",
            telefone="27999999999",
            genero="Masculino",
            logradouro="Rua Teste",
            numero="123",
            bairro="Centro",
            complemento="Apto 1",
            cep="29000000",
            data_nascimento="2000-01-01",
            tipo_usuario="contratante"
        )
        id_usuario = usuario_repo.insert(usuario_teste)

        contratante_repo.create_table()
        contratante_teste = Contratante(
            id=id_usuario,
            nota=4.5,
            numero_contratacoes=2
        )
        return contratante_teste
    
    def _montar_contratante2(self):
        uf_repo.create_table()
        uf_teste = Uf(0, "Outro UF")
        id_uf = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Outra Cidade", Uf(id_uf, "Outro UF"))
        id_cidade = cidade_repo.insert(cidade_teste)

        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade,
            nome="Usuário 2",
            sobrenome="Contratante",
            nome_usuario="contratante_teste2",
            senha="senha456",
            email="contratante2@email.com",
            cpf="98765432100",
            telefone="28988888888",
            genero="Feminino",
            logradouro="Avenida Exemplo",
            numero="456",
            bairro="Bairro Novo",
            complemento="Casa",
            cep="29100000",
            data_nascimento="1995-05-05",
            tipo_usuario="contratante"
        )
        id_usuario = usuario_repo.insert(usuario_teste)

        contratante_repo.create_table()
        contratante_teste = Contratante(
            id=id_usuario,
            nota=3.8,
            numero_contratacoes=5
        )
        return contratante_teste

    def _assert_contratantes(self, esperado: Contratante, obtido: Contratante):
        assert esperado.id == obtido.id, f"ID esperado {esperado.id}, mas obtido {obtido.id}"
        assert esperado.nota == obtido.nota, f"Nota esperada {esperado.nota}, mas obtida {obtido.nota}"
        assert esperado.numero_contratacoes == obtido.numero_contratacoes, f"Número de contratações esperado {esperado.numero_contratacoes}, mas obtido {obtido.numero_contratacoes}"