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
from data.contratacao.contratacao_repo import ContratacaoRepo as contratacao_repo
from data.contratacao.contratacao_model import Contratacao


class TestContratacaoRepo:
    def test_create_table_contratacao(self, test_db):
        resultado = contratacao_repo.create_table()
        assert resultado == True, "A criação da tabela deveria retornar True"

    def test_insert_contratacao(self, test_db):
        # Arrange
        contratacao = self._montar_contratacao1()
        # Act
        id_contratacao = contratacao_repo.insert(contratacao)
        # Assert
        contratacao.id = id_contratacao
        contratacao_db = contratacao_repo.get_by_id(id_contratacao)
        self._assert_contratacoes(esperado=contratacao, obtido=contratacao_db)

    def test_get_by_id(self, test_db):
        # Arrange
        contratacao = self._montar_contratacao1()
        id_contratacao = contratacao_repo.insert(contratacao)
        # Act
        contratacao_db = contratacao_repo.get_by_id(id_contratacao)
        # Assert
        contratacao.id = id_contratacao
        contratacao_db = contratacao_repo.get_by_id(id_contratacao)
        self._assert_contratacoes(esperado=contratacao, obtido=contratacao_db)
        
    def test_count_contratacao(self, test_db):
        # Arrange
        contratacao1 = self._montar_contratacao1()
        contratacao2 = self._montar_contratacao2()
        id_contratacao1 = contratacao_repo.insert(contratacao1)
        id_contratacao2 = contratacao_repo.insert(contratacao2)
        assert id_contratacao1 is not None, "Falha ao inserir contratacao1"
        assert id_contratacao2 is not None, "Falha ao inserir contratacao2"
        # Act
        count = contratacao_repo.count()
        # Assert
        assert count == 2, "Contagem de contratações deveria ser igual a 2"

    def test_get_all_contratacao(self, test_db):
        # Arrange
        contratacao1 = self._montar_contratacao1()
        contratacao2 = self._montar_contratacao2()
        id_contratacao1 = contratacao_repo.insert(contratacao1)
        id_contratacao2 = contratacao_repo.insert(contratacao2)
        contratacao1.id = id_contratacao1
        contratacao2.id = id_contratacao2
        contratacoes_esperadas  = [contratacao1, contratacao2]
        # Act
        contratacoes = contratacao_repo.get_all()
        # Assert
        assert len(contratacoes) == 2, "Deveria retornar duas contratações"
        for i in range(2):
            self._assert_contratacoes(esperado=contratacoes_esperadas[i], obtido=contratacoes[i])

    def test_update_contratacao(self, test_db):
        # Arrange
        contratacao = self._montar_contratacao1()
        id_contratacao = contratacao_repo.insert(contratacao)
        contratacao_db = contratacao_repo.get_by_id(id_contratacao)
        # Act
        contratacao_db.id = id_contratacao
        contratacao_db.valor = 1500.0
        contratacao_db.status_pagamento = "Pendente"
        contratacao_db.nota = 4.0
        contratacao_db.comentario = "Bom serviço"
        contratacao_db.autor = "Cliente Atualizado"
        resultado = contratacao_repo.update(contratacao_db)
        contratacao_atualizada = contratacao_repo.get_by_id(id_contratacao)
        # Assert
        assert resultado == True, f"Esperado True, obtido {resultado}"
        assert contratacao_atualizada.valor == 1500.0, f"Esperado valor 1500.0, obtido {contratacao_atualizada.valor}"
        assert contratacao_atualizada.status_pagamento == "Pendente", f"Esperado status_pagamento 'Pendente', obtido {contratacao_atualizada.status_pagamento}"
        assert contratacao_atualizada.nota == 4.0, f"Esperado nota 4.0, obtido {contratacao_atualizada.nota}"
        assert contratacao_atualizada.comentario == "Bom serviço", f"Esperado comentário 'Bom serviço', obtido {contratacao_atualizada.comentario}"
        assert contratacao_atualizada.autor == "Cliente Atualizado", f"Esperado autor 'Cliente Atualizado', obtido {contratacao_atualizada.autor}"

    def test_get_all_paged(self, test_db):
        # Arrange
        contratacao1 = self._montar_contratacao1()
        contratacao2 = self._montar_contratacao2()
        id_contratacao1 = contratacao_repo.insert(contratacao1)
        id_contratacao2 = contratacao_repo.insert(contratacao2)
        contratacao1.id = id_contratacao1
        contratacao2.id = id_contratacao2
        contratacoes_esperadas = [contratacao1, contratacao2]

        # Act
        contratacoes = contratacao_repo.get_all_paged(page_number=1, page_size=10)

        # Assert
        assert len(contratacoes) == 2, "Deveria retornar duas contratações"
        for i in range(2):
            self._assert_contratacoes(esperado=contratacoes_esperadas[i], obtido=contratacoes[i])

    def test_search_paged(self, test_db):
        # Arrange
        contratacao1 = self._montar_contratacao1()
        contratacao2 = self._montar_contratacao2()
        id_contratacao1 = contratacao_repo.insert(contratacao1)
        id_contratacao2 = contratacao_repo.insert(contratacao2)
        contratacao1.id = id_contratacao1
        contratacao2.id = id_contratacao2
        contratacoes_esperadas = [contratacao1, contratacao2]
        # Act
        contratacoes = contratacao_repo.search_paged(termo="Usuário", page_number=1, page_size=10)
        # Assert
        assert len(contratacoes) == 2, "Deveria retornar duas contratações na busca"
        for i in range(2):
            self._assert_contratacoes(esperado=contratacoes_esperadas[i], obtido=contratacoes[i])

    def test_delete_contratacao(self, test_db):
        # Arrange
        contratacao = self._montar_contratacao1()
        id_contratacao = contratacao_repo.insert(contratacao)
        # Act
        resultado = contratacao_repo.delete(id_contratacao)
        # Assert
        assert resultado == True
        contratacao_db = contratacao_repo.get_by_id(id_contratacao)
        assert contratacao_db is None

    def _montar_contratacao1(self):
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
        musico_repo.create_table()
        musico_teste = Musico(id=id_usuario_inserido, experiencia="experiencia 1")
        id_musico_inserido = musico_repo.insert(musico_teste)
        agenda_repo.create_table()
        agenda = Agenda(
            id=0,
            id_musico=id_musico_inserido,
            data_hora="2025-07-01 10:00:00",
            disponivel=True,
        )
        id_agenda_inserida = agenda_repo.insert(agenda)

        uf_teste = Uf(0, "UF Contratante")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_teste = Cidade(
            0, "Cidade Contratante", Uf(id_uf_inserida, "UF Contratante")
        )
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
            verificado=True,
        )
        id_usuario_inserido2 = usuario_repo.insert(usario_teste2)
        contratante_repo.create_table()
        contratante = Contratante(
            id=id_usuario_inserido2, nota=4.0, numero_contratacoes=2
        )
        id_contratante_inserido = contratante_repo.insert(contratante)
        servico_repo.create_table()
        servico_teste1 = Servico(0, "Test Servico")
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
            aprovado=True,
        )
        id_agendamento_inserido = agendamento_repo.insert(agendamento)
        contratacao_repo.create_table()
        contratacao_teste = Contratacao(
            id=0,
            id_agendamento=id_agendamento_inserido,
            data_hora="2025-07-01 10:00:00",
            valor=3.4,
            status_pagamento="pago",
            nota=2.4,
            comentario="adsadsd",
            autor="José",
        )
        return contratacao_teste

    def _montar_contratacao2(self):
    # UF e cidade do músico
        uf_repo.create_table()
        uf_teste = Uf(0, "Test UF 2")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_repo.create_table()
        cidade_teste = Cidade(0, "Test Cidade 2", Uf(id_uf_inserida, "Test UF 2"))
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        # Usuário músico
        usuario_repo.create_table()
        usuario_teste = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="Usuário 2",
            sobrenome="Silva 2",
            nome_usuario="usuario_teste2",
            senha="senha456",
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
            verificado=False,
        )
        id_usuario_inserido = usuario_repo.insert(usuario_teste)

        # Músico
        musico_repo.create_table()
        musico_teste = Musico(id=id_usuario_inserido, experiencia="experiencia 2")
        id_musico_inserido = musico_repo.insert(musico_teste)

        # Agenda
        agenda_repo.create_table()
        agenda = Agenda(
            id=0,
            id_musico=id_musico_inserido,
            data_hora="2025-08-01 15:00:00",
            disponivel=True,
        )
        id_agenda_inserida = agenda_repo.insert(agenda)

        # UF e cidade do contratante
        uf_teste = Uf(0, "UF Contratante 2")
        id_uf_inserida = uf_repo.insert(uf_teste)

        cidade_teste = Cidade(
            0, "Cidade Contratante 2", Uf(id_uf_inserida, "UF Contratante 2")
        )
        id_cidade_inserida = cidade_repo.insert(cidade_teste)

        # Usuário contratante
        usuario_teste2 = Usuario(
            id=0,
            id_cidade=id_cidade_inserida,
            nome="Maria",
            sobrenome="Oliveira",
            nome_usuario="contratante2",
            senha="senha_contratante2",
            email="contratante2@email.com",
            cpf="55566677799",
            telefone="27999990001",
            genero="Feminino",
            logradouro="Rua Secundária",
            numero=321,
            bairro="Bairro Contratante 2",
            complemento="Casa 4",
            cep="29200001",
            data_nascimento="1992-03-10",
            tipo_usuario="contratante",
            foto_perfil=None,
            foto_banner=None,
            descricao="Cliente interessado em contratar músicos",
            verificado=True,
        )
        id_usuario_inserido2 = usuario_repo.insert(usuario_teste2)

        # Contratante
        contratante_repo.create_table()
        contratante = Contratante(id=id_usuario_inserido2, nota=4.5, numero_contratacoes=1)
        id_contratante_inserido = contratante_repo.insert(contratante)

        # Serviço
        servico_repo.create_table()
        servico_teste1 = Servico(0, "Test Servico 2")
        id_servico_inserido = servico_repo.insert(servico_teste1)

        # Agendamento
        agendamento_repo.create_table()
        agendamento = Agendamento(
            id=0,
            id_musico=id_musico_inserido,
            id_contratante=id_contratante_inserido,
            id_agenda=id_agenda_inserida,
            id_servico=id_servico_inserido,
            descricao="descrição teste 2",
            valor=5.5,
            data_hora="2025-08-01 15:00:00",
            taxa_aprovacao=0.2,
            aprovado=False,
        )
        id_agendamento_inserido = agendamento_repo.insert(agendamento)

        # Contratação
        contratacao_repo.create_table()
        contratacao_teste = Contratacao(
            id=0,
            id_agendamento=id_agendamento_inserido,
            data_hora="2025-08-01 15:00:00",
            valor=4.0,
            status_pagamento="pendente",
            nota=3.0,
            comentario="Comentário teste 2",
            autor="Ana",
        )

        return contratacao_teste

    def _assert_contratacoes(self, esperado: Contratacao, obtido: Contratacao):
        assert obtido.id == esperado.id, f"ID esperado: {esperado.id}, obtido: {obtido.id}"
        assert obtido.data_hora == esperado.data_hora, f"Data/hora esperada: {esperado.data_hora}, obtida: {obtido.data_hora}"
        assert obtido.valor == esperado.valor, f"Valor esperado: {esperado.valor}, obtido: {obtido.valor}"
        assert obtido.status_pagamento == esperado.status_pagamento, f"Status de pagamento esperado: {esperado.status_pagamento}, obtido: {obtido.status_pagamento}"
        assert obtido.nota == esperado.nota, f"Nota esperada: {esperado.nota}, obtida: {obtido.nota}"
        assert obtido.comentario == esperado.comentario, f"Comentário esperado: {esperado.comentario}, obtido: {obtido.comentario}"
        assert obtido.autor == esperado.autor, f"Autor esperado: {esperado.autor}, obtido: {obtido.autor}"
