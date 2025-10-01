import sys
import os
from data.agenda.agenda_model import Agenda
from data.agenda.agenda_repo import AgendaRepo as agenda_repo
from data.cidade.cidade_model import Cidade
from data.musico.musico_model import Musico
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo

class TestAgendaRepo:
    def test_create_table_agenda(self, test_db):
        resultado = agenda_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"
    
    def test_insert_agenda(self, test_db):
        # Arrange
        agenda = self.montar_agenda1()
        # Act
        id_agenda = agenda_repo.insert(agenda)
        # Assert
        agenda.id = id_agenda
        assert id_agenda is not None
        agenda_db = agenda_repo.get_by_id(id_agenda)
        self._assert_agendas(esperado=agenda, obtido=agenda_db)
        
    def test_get_by_id(self, test_db):
        # Arrange
        agenda = self.montar_agenda1()
        id_agenda = agenda_repo.insert(agenda)
        agenda.id = id_agenda
        # Act
        agenda_db = agenda_repo.get_by_id(id_agenda)
        # Assert
        self._assert_agendas(esperado=agenda, obtido=agenda_db)

    def test_get_by_id_musico(self, test_db):
        # Arrange
        agenda = self.montar_agenda1()
        id_agenda = agenda_repo.insert(agenda)
        agenda.id = id_agenda
        # Act
        agenda_musico = agenda_repo.get_by_id_musico(agenda.id_musico)
        # Assert
        for i in agenda_musico:
            assert (resultado := i.id_musico.id.id) == agenda.id_musico, f"O id do músico deveria ser igual a {agenda.id_musico}, mas foi obtido {resultado}"
    
    def test_get_all_paged(self, test_db):
        # Arrange
        agenda1 = self.montar_agenda1()
        agenda2 = self.montar_agenda2()
        id_agenda1 = agenda_repo.insert(agenda1)
        id_agenda2 = agenda_repo.insert(agenda2)
        agenda1.id = id_agenda1
        agenda2.id = id_agenda2
        agendas_esperadas = [agenda1, agenda2]
        # Act
        agendas = agenda_repo.get_all_paged(page_number=1, page_size=10)
        # Assert
        assert (resultado := len(agendas)) == 2, f"Deveria retornar 2 agendas, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_agendas(esperado=agendas_esperadas[i], obtido=agendas[i])

    def test_search_paged(self, test_db):
        # Arrange
        agenda1 = self.montar_agenda1()
        agenda2 = self.montar_agenda2()
        id_agenda1 = agenda_repo.insert(agenda1)
        id_agenda2 = agenda_repo.insert(agenda2)
        agenda1.id = id_agenda1
        agenda2.id = id_agenda2
        agendas_esperadas = [agenda1, agenda2]
        # Act
        agendas = agenda_repo.search_paged(termo="Usuário", page_number=1, page_size=10)
        # Assert
        assert (resultado := len(agendas)) == 2, f"Deveria retornar 2 agendas, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_agendas(esperado=agendas_esperadas[i], obtido=agendas[i])

    def test_count(self, test_db):
        # Arrange
        agenda1 = self.montar_agenda1()
        agenda2 = self.montar_agenda2()
        agenda_repo.insert(agenda1)
        agenda_repo.insert(agenda2)
        # Act
        count = agenda_repo.count()
        # Assert
        assert count == 2, "Contagem de agendas deveria ser igual a 2"

    def test_get_all(self, test_db):
        # Arrange
        agenda1 = self.montar_agenda1()
        agenda2 = self.montar_agenda2()
        id_agenda1 = agenda_repo.insert(agenda1)
        id_agenda2 = agenda_repo.insert(agenda2)
        agenda1.id = id_agenda1
        agenda2.id = id_agenda2
        agendas_esperadas = [agenda1, agenda2]
        # Act
        agendas = agenda_repo.get_all()
        # Assert
        assert (resultado := len(agendas)) == 2, f"Deveria retornar 2 agendas, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_agendas(esperado=agendas_esperadas[i], obtido=agendas[i])

    def test_update_agenda(self, test_db):
        # Arrange
        agenda = self.montar_agenda1()
        id_agenda = agenda_repo.insert(agenda)
        agenda_db = agenda_repo.get_by_id(id_agenda)
        # Act
        agenda_db.id_musico = agenda_db.id_musico.id.id
        agenda_db.data_hora = data_nova = "2025-09-01 10:00:00"
        agenda_db.disponivel = False
        resultado = agenda_repo.update(agenda_db)
        # Assert
        agenda_db = agenda_repo.get_by_id(id_agenda)
        assert resultado is True, "Update da agenda deveria retornar True"
        assert agenda_db.data_hora == data_nova, f"Data e hora deveriam ser {data_nova}, mas foi obtido {agenda_db.data_hora}"
        assert agenda_db.disponivel == False, f"Disponível deveria ser False, mas foi obtido {agenda_db.disponivel}"

    def test_delete_agenda(self, test_db):
        # Arrange
        agenda = self.montar_agenda1()
        id_agenda = agenda_repo.insert(agenda)
        # Act
        resultado = agenda_repo.delete(id_agenda)
        # Assert
        assert resultado == True, "Deleção da agenda deveria retornar True"
        agenda_db = agenda_repo.get_by_id(id_agenda)
        assert agenda_db is None, "Agenda não deveria existir após deleção"
        
    def montar_agenda1(self):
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
        agenda_repo.create_table()
        agenda = Agenda(
            id=0,
            id_musico=id_musico_inserido,
            data_hora="2025-07-01 10:00:00",
            disponivel=True
        )
        return agenda
    
    def montar_agenda2(self):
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
            sobrenome="Souza",
            nome_usuario="usuario_teste2",
            senha="senha456",
            email="teste2@email.com",
            cpf="98765432100",
            telefone="27999999992",
            genero="Feminino",
            logradouro="Avenida Exemplo",
            numero=456,
            bairro="Bairro Novo",
            complemento="Casa 2",
            cep="29100000",
            data_nascimento="1995-05-15",
            tipo_usuario="musico",
            foto_perfil=None,
            foto_banner=None,
            descricao="Cantora de MPB",
            verificado=True
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste)

        musico_repo.create_table()
        musico_teste = Musico(
            id=id_usuario_inserido,
            experiencia="experiencia 2"
        )
        id_musico_inserido = musico_repo.insert(musico_teste)

        agenda_repo.create_table()
        agenda = Agenda(
            id=0,
            id_musico=id_musico_inserido,
            data_hora="2025-07-02 15:30:00",
            disponivel=False
        )
        return agenda

    def _assert_agendas(self, esperado: Agenda, obtido: Agenda):
        assert obtido is not None, "Agenda não deveria ser None após a operação"
        assert obtido.id == esperado.id, f"ID da agenda deveria ser {esperado.id}, mas foi {obtido.id}"
        assert obtido.id_musico.id.id == esperado.id_musico, (
            f"ID do músico deveria ser {esperado.id_musico}, mas foi {obtido.id_musico.id.id}"
        )
        assert obtido.data_hora == esperado.data_hora, (
            f"Data/hora deveria ser {esperado.data_hora}, mas foi {obtido.data_hora}"
        )
        assert obtido.disponivel == esperado.disponivel, (
            f"Disponibilidade deveria ser {esperado.disponivel}, mas foi {obtido.disponivel}"
    )
