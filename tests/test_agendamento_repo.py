from data.servico.servico_repo import ServicoRepo as servico_repo
from data.servico.servico_model import Servico
from data.uf.uf_repo import UfRepo as uf_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.cidade.cidade_model import Cidade 
from data.uf.uf_model import Uf
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.usuario.usuario_model import Usuario
from data.contratante.contratante_repo import ContratanteRepo as contratante_repo
from data.contratante.contratante_model import Contratante
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.musico.musico_model import Musico
from data.agenda.agenda_repo import AgendaRepo as agenda_repo
from data.agenda.agenda_model import Agenda
from data.agendamento.agendamento_repo import AgendamentoRepo as agendamento_repo
from data.agendamento.agendamento_model import Agendamento

class TestAgendamentoRepo:
    def test_create_table_agendamento(self, test_db):
        resultado = agendamento_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"

    def test_insert_agendamento(self, test_db):
        # Arrange
        agendamento = self.montar_agendamento1()
        # Act
        id_agendamento = agendamento_repo.insert(agendamento)
        # Assert
        agendamento_db = agendamento_repo.get_by_id(id_agendamento)
        agendamento.id = id_agendamento
        self._assert_agendamentos(esperado=agendamento, obtido=agendamento_db)

    def test_get_by_id(self, test_db):
        # Arrange
        agendamento = self.montar_agendamento1()
        id_agendamento = agendamento_repo.insert(agendamento)
        agendamento.id = id_agendamento
        # Act
        agendamento_db = agendamento_repo.get_by_id(id_agendamento)
        # Assert
        self._assert_agendamentos(esperado=agendamento, obtido=agendamento_db)

    def test_get_by_tipo_servico_agendamento(self, test_db):
        # Arrange
        agendamento1 = self.montar_agendamento1()
        agendamento2 = self.montar_agendamento2()
        id_agendamento1 = agendamento_repo.insert(agendamento1)
        id_agendamento2 = agendamento_repo.insert(agendamento2)
        agendamento1.id = id_agendamento1
        agendamento2.id = id_agendamento2
        agendamentos_esperados = [agendamento1, agendamento2]
        # Act
        agendamentos = agendamento_repo.get_by_tipo_servico("Test Servico")
        # Assert
        assert (resultado := len(agendamentos)) == 1, f"Deveria retornar 1 agenda, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_agendamentos(esperado=agendamentos_esperados[i], obtido=agendamentos[i])
            
    def test_get_by_id_musico_agendamento(self, test_db):
        # Arrange
        agendamento = self.montar_agendamento1()
        id_agendamento1 = agendamento_repo.insert(agendamento)
        agendamento.id = id_agendamento1
        # Act
        resultados = agendamento_repo.get_by_id_musico(agendamento.id_musico)
        # Assert
        self._assert_agendamentos(esperado=agendamento, obtido=resultados[0])

    def test_get_by_id_contratante_agendamento(self, test_db):
        # Arrange
        agendamento = self.montar_agendamento1()
        id_agendamento1 = agendamento_repo.insert(agendamento)
        agendamento.id = id_agendamento1
        # Act
        resultados = agendamento_repo.get_by_id_contratante(agendamento.id_contratante)
        # Assert
        self._assert_agendamentos(esperado=agendamento, obtido=resultados[0])

    def test_get_all_paged_agendamento(self, test_db):
        # Arrange
        agendamento1 = self.montar_agendamento1()
        agendamento2 = self.montar_agendamento2()
        id_agendamento1 = agendamento_repo.insert(agendamento1)
        id_agendamento2 = agendamento_repo.insert(agendamento2)
        agendamento1.id = id_agendamento1
        agendamento2.id = id_agendamento2
        agendamentos_esperados = [agendamento1, agendamento2]
        # Act
        page1 = agendamento_repo.get_all_paged(page_size=1, page_number=0)
        page2 = agendamento_repo.get_all_paged(page_size=2, page_number=0)
        # Assert
        assert (resultado1 := len(page1)) == 1, f"Deveria retornar apenas um item, mas retornou {resultado1}"
        self._assert_agendamentos(esperado=agendamento1, obtido=page1[0])
        assert (resultado2 := len(page2)) == 2, f"Deveria retornar dois itens, mas retornou {resultado2}"
        for i in range(resultado2):
            self._assert_agendamentos(esperado=agendamentos_esperados[i], obtido=page2[i])
      
    def test_search_paged_agendamento(self, test_db):
        # Arrange
        agendamento1 = self.montar_agendamento1()
        agendamento2 = self.montar_agendamento2()
        id_agendamento1 = agendamento_repo.insert(agendamento1)
        id_agendamento2 = agendamento_repo.insert(agendamento2)
        agendamento1.id = id_agendamento1
        agendamento2.id = id_agendamento2
        agendamentos_esperados = [agendamento1, agendamento2]
        # Act
        resultados = agendamento_repo.search_paged(termo="Test Servico", page_number=1, page_size=2)
        # Assert
        assert any(
            "Usuário" in (r.id_contratante.id.nome or "") or
            "Usuário" in (r.id_musico.id.nome or "") or
            "Usuário" in (r.id_contratante.id.sobrenome or "") or
            "Usuário" in (r.id_musico.id.sobrenome or "") or
            "Usuário" in (r.id_servico.nome or "")
            for r in resultados
            )
      
    def test_get_all_agendamento(self, test_db):
        # Arrange
        agendamento1 = self.montar_agendamento1()
        agendamento2 = self.montar_agendamento2()
        id_agendamento1 = agendamento_repo.insert(agendamento1)
        id_agendamento2 = agendamento_repo.insert(agendamento2)
        agendamento1.id = id_agendamento1
        agendamento2.id = id_agendamento2
        agendamentos_esperados = [agendamento1, agendamento2]
        # Act
        agendamentos = agendamento_repo.get_all()
        # Assert
        assert (resultado := len(agendamentos)) == 2, f"Deveria retornar 2 agendas, mas retornou {resultado}"
        for i in range(resultado):
            self._assert_agendamentos(esperado=agendamentos_esperados[i], obtido=agendamentos[i])
  
    def test_count_agendamento(self, test_db):
        # Arrange
        agendamento1 = self.montar_agendamento1()
        agendamento2 = self.montar_agendamento2()
        agendamento_repo.insert(agendamento1)
        agendamento_repo.insert(agendamento2)
        # Act
        count = agendamento_repo.count()
        # Assert
        assert count == 2, "Contagem de agendamentos deveria ser igual a 2"

    def test_update_agendamento(self, test_db):
        # Arrange
        agendamento = self.montar_agendamento1()
        id_agendamento = agendamento_repo.insert(agendamento)
        agendamento_db = agendamento_repo.get_by_id(id_agendamento)
        #Adicionando serviço extra
        servico_teste3 =  Servico(0, "Show na praia")
        id_servico_inserido = servico_repo.insert(servico_teste3)
        # Act
        agendamento_db.id_servico = id_servico_inserido
        agendamento_db.valor = 1500.0
        resultado = agendamento_repo.update(agendamento_db)
        agendamento_atualizado = agendamento_repo.get_by_id(id_agendamento)
        # Assert
        assert resultado == True
        assert agendamento_atualizado.id_servico.id == id_servico_inserido
        assert agendamento_atualizado.valor == 1500.0

    def test_delete_agendamento(self, test_db):
        # Arrange
        agendamento = self.montar_agendamento1()
        id_agendamento = agendamento_repo.insert(agendamento)
        # Act
        resultado = agendamento_repo.delete(id_agendamento)
        # Assert
        assert resultado == True
        agendamento_db = agendamento_repo.get_by_id(id_agendamento)
        assert agendamento_db is None
        
    def montar_agendamento1(self):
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
        id_agenda_inserida = agenda_repo.insert(agenda)
        
        uf_teste = Uf(0, "UF Contratante")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_teste = Cidade(0, "Cidade Contratante", Uf(id_uf_inserida, "UF Contratante"))
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        usario_teste2 = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="João",
            sobrenome="Pereira",
            nome_usuario="contratante1",
            senha="senha_contratante",
            email="contratante1@email.com",
            cpf="55566677788",
            telefone="27999990000",
            genero="Masculino",
            logradouro="Rua Principal",
            numero=789,
            bairro="Bairro Contratante",
            complemento="Casa 3",
            cep="29200000",
            data_nascimento="1990-09-20",
            tipo_usuario="contratante",  
            foto_perfil=None,
            foto_banner=None,
            descricao="Cliente interessado em contratar músicos",
            verificado=True
        )
        id_usuario_inserido2 = usuario_repo.insert(usario_teste2)
        contratante_repo.create_table()
        contratante = Contratante (
            id=id_usuario_inserido2,
            nota=4.0,
            numero_contratacoes=2
        )
        id_contratante_inserido = contratante_repo.insert(contratante)
        servico_repo.create_table()
        servico_teste1 =  Servico(0, "Test Servico")
        id_servico_inserido = servico_repo.insert(servico_teste1)

        agendamento_repo.create_table()
        agendamento = Agendamento(
            id=0,
            id_musico=id_musico_inserido,
            id_contratante=id_contratante_inserido,
            id_agenda=id_agenda_inserida,
            id_servico=id_servico_inserido,
            descricao="descrição teste",
            valor=4.5,
            data_hora="2025-07-01 10:00:00",
            taxa_aprovacao=0.1,
            aprovado=True
        )
        print(agendamento)
        return agendamento
    
    def montar_agendamento2(self):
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
            sobrenome="Oliveira",
            nome_usuario="usuario_teste2",
            senha="senha456",
            email="teste2@email.com",
            cpf="11122233344",
            telefone="27999999992",
            genero="Feminino",
            logradouro="Rua Nova",
            numero=456,
            bairro="Bairro Novo",
            complemento="Apto 202",
            cep="29110000",
            data_nascimento="1998-03-10",
            tipo_usuario="musico",
            foto_perfil=None,
            foto_banner=None,
            descricao="Cantora profissional",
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
            data_hora="2025-08-15 20:00:00",
            disponivel=True
        )
        id_agenda_inserida = agenda_repo.insert(agenda)

        uf_teste = Uf(0, "UF Contratante 2")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_teste = Cidade(0, "Cidade Contratante 2", Uf(id_uf_inserida, "UF Contratante 2"))
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        usuario_teste2 = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="Maria",
            sobrenome="Fernandes",
            nome_usuario="contratante2",
            senha="senha_contratante2",
            email="contratante2@email.com",
            cpf="99988877766",
            telefone="27999990001",
            genero="Feminino",
            logradouro="Avenida Central",
            numero=321,
            bairro="Centro",
            complemento="Sala 10",
            cep="29300000",
            data_nascimento="1985-12-05",
            tipo_usuario="contratante",
            foto_perfil=None,
            foto_banner=None,
            descricao="Organizadora de eventos",
            verificado=False
        )
        id_usuario_inserido2 = usuario_repo.insert(usuario_teste2)

        contratante_repo.create_table()
        contratante = Contratante(
            id=id_usuario_inserido2,
            nota=4.8,
            numero_contratacoes=5
        )
        id_contratante_inserido = contratante_repo.insert(contratante)
        servico_repo.create_table()
        servico_teste2 = Servico(0, "Show Particular")
        id_servico_inserido = servico_repo.insert(servico_teste2)

        agendamento_repo.create_table()
        agendamento = Agendamento(
            id=0,
            id_musico=id_musico_inserido,
            id_contratante=id_contratante_inserido,
            id_agenda=id_agenda_inserida,
            id_servico=id_servico_inserido,
            descricao="Show em festa de aniversário",
            valor=1200.0,
            data_hora="2025-08-15 20:00:00",
            taxa_aprovacao=0.2,
            aprovado=False
        )
        return agendamento

    def _assert_agendamentos(self, esperado: Agendamento, obtido: Agendamento):
        assert obtido is not None, "Agendamento não deveria ser None após inserção"
        assert obtido.id == esperado.id, f"Id deveria ser {esperado.id}, mas foi {obtido.id}"
        assert obtido.id_musico.id.id == esperado.id_musico, (
            f"Id do músico deveria ser {esperado.id_musico}, mas foi {obtido.id_musico.id}"
        )
        assert obtido.id_contratante.id.id == esperado.id_contratante, (
            f"Id do contratante deveria ser {esperado.id_contratante}, mas foi {obtido.id_contratante.id}"
        )
        assert obtido.id_agenda.id == esperado.id_agenda, (
            f"Id da agenda deveria ser {esperado.id_agenda}, mas foi {obtido.id_agenda.id}"
        )
        assert obtido.id_servico.id == esperado.id_servico, (
            f"Id do serviço deveria ser {esperado.id_servico}, mas foi {obtido.id_servico.id}"
        )
        assert obtido.descricao == esperado.descricao, (
            f"Descrição deveria ser '{esperado.descricao}', mas foi '{obtido.descricao}'"
        )
        assert obtido.valor == esperado.valor, (
            f"Valor deveria ser {esperado.valor}, mas foi {obtido.valor}"
        )
        assert obtido.data_hora == esperado.data_hora, (
            f"Data/hora deveria ser {esperado.data_hora}, mas foi {obtido.data_hora}"
        )
        assert obtido.taxa_aprovacao == esperado.taxa_aprovacao, (
            f"Taxa de aprovação deveria ser {esperado.taxa_aprovacao}, mas foi {obtido.taxa_aprovacao}"
        )
        assert obtido.aprovado == esperado.aprovado, (
            f"Aprovado deveria ser {esperado.aprovado}, mas foi {obtido.aprovado}"
        )
