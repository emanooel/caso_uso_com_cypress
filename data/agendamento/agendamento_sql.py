SQL_CREATE_TABLE_AGENDAMENTO = """
CREATE TABLE IF NOT EXISTS agendamento (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_musico INTEGER NOT NULL,
    id_contratante INTEGER NOT NULL,
    id_agenda INTEGER NOT NULL,
    id_servico INTEGER NOT NULL,
    descricao TEXT NOT NULL,
    valor REAL NOT NULL,
    data_hora TEXT NOT NULL,
    taxa_aprovacao REAL NOT NULL,
    aprovado BOOLEAN NOT NULL DEFAULT FALSE,
    FOREIGN KEY (id_musico) REFERENCES musico(id),
    FOREIGN KEY (id_contratante) REFERENCES contratante(id),
    FOREIGN KEY (id_agenda) REFERENCES agenda(id),
    FOREIGN KEY (id_servico) REFERENCES servico(id) ON DELETE RESTRICT
);
"""

SQL_INSERT_AGENDAMENTO = """
INSERT INTO agendamento (id_musico, id_contratante, id_agenda, id_servico, descricao, valor, data_hora, taxa_aprovacao, aprovado)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
"""

SQL_SELECT_AGENDAMENTO_BY_ID = """
SELECT 
    ag.id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico,
    s.nome AS nome_servico, ag.descricao, ag.valor, ag.data_hora, ag.taxa_aprovacao, ag.aprovado,
    u.nome AS nome_contratante,
    u.sobrenome AS sobrenome_contratante,
    u.nome_usuario AS nome_usuario_contratante,
    u.email AS email_contratante,
    um.nome AS nome_musico,
    um.sobrenome AS sobrenome_musico,
    um.nome_usuario AS nome_usuario_musico,
    um.email AS email_musico
FROM agendamento ag
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
JOIN servico s ON ag.id_servico = s.id
JOIN contratante c ON ag.id_contratante = c.id
JOIN usuario u ON c.id = u.id
WHERE ag.id = ?;
"""

SQL_SELECT_AGENDAMENTO_BY_TIPO = """
SELECT 
    ag.id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico,
    s.nome AS nome_servico, ag.descricao, ag.valor, ag.data_hora, ag.taxa_aprovacao, ag.aprovado,
    u.nome AS nome_contratante,
    u.sobrenome AS sobrenome_contratante,
    u.nome_usuario AS nome_usuario_contratante,
    u.email AS email_contratante,
    um.nome AS nome_musico,
    um.sobrenome AS sobrenome_musico,
    um.nome_usuario AS nome_usuario_musico,
    um.email AS email_musico
FROM agendamento ag
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
JOIN servico s ON ag.id_servico = s.id
JOIN contratante c ON ag.id_contratante = c.id
JOIN usuario u ON c.id = u.id
WHERE ag.id_servico = ?;
"""

SQL_SELECT_AGENDAMENTO_BY_MUSICO = """
SELECT 
    ag.id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico,
    s.nome AS nome_servico, ag.descricao, ag.valor, ag.data_hora, ag.taxa_aprovacao, ag.aprovado,
    u.nome AS nome_contratante,
    u.sobrenome AS sobrenome_contratante,
    u.nome_usuario AS nome_usuario_contratante,
    u.email AS email_contratante,
    um.nome AS nome_musico,
    um.sobrenome AS sobrenome_musico,
    um.nome_usuario AS nome_usuario_musico,
    um.email AS email_musico
FROM agendamento ag
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
JOIN servico s ON ag.id_servico = s.id
JOIN contratante c ON ag.id_contratante = c.id
JOIN usuario u ON c.id = u.id
WHERE ag.id_musico = ?;
"""

SQL_SELECT_AGENDAMENTO_BY_CONTRATANTE = """
SELECT 
    ag.id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico,
    s.nome AS nome_servico, ag.descricao, ag.valor, ag.data_hora, ag.taxa_aprovacao, ag.aprovado,
    u.nome AS nome_contratante,
    u.sobrenome AS sobrenome_contratante,
    u.nome_usuario AS nome_usuario_contratante,
    u.email AS email_contratante,
    um.nome AS nome_musico,
    um.sobrenome AS sobrenome_musico,
    um.nome_usuario AS nome_usuario_musico,
    um.email AS email_musico
FROM agendamento ag
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
JOIN servico s ON ag.id_servico = s.id
JOIN contratante c ON ag.id_contratante = c.id
JOIN usuario u ON c.id = u.id
WHERE ag.id_contratante = ?;
"""

SQL_SELECT_RANGE_AGENDAMENTO = """
SELECT 
    ag.id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico,
    s.nome AS nome_servico, ag.descricao, ag.valor, ag.data_hora, ag.taxa_aprovacao, ag.aprovado,
    u.nome AS nome_contratante,
    u.sobrenome AS sobrenome_contratante,
    u.nome_usuario AS nome_usuario_contratante,
    u.email AS email_contratante,
    um.nome AS nome_musico,
    um.sobrenome AS sobrenome_musico,
    um.nome_usuario AS nome_usuario_musico,
    um.email AS email_musico
FROM agendamento ag
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
JOIN servico s ON ag.id_servico = s.id
JOIN contratante c ON ag.id_contratante = c.id
JOIN usuario u ON c.id = u.id
ORDER BY ag.id
LIMIT ? OFFSET ?;
"""

SQL_SELECT_RANGE_BUSCA_AGENDAMENTO = """
SELECT 
    ag.id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico,
    s.nome AS nome_servico, ag.descricao, ag.valor, ag.data_hora, ag.taxa_aprovacao, ag.aprovado,
    u.nome AS nome_contratante,
    u.sobrenome AS sobrenome_contratante,
    u.nome_usuario AS nome_usuario_contratante,
    u.email AS email_contratante,
    um.nome AS nome_musico,
    um.sobrenome AS sobrenome_musico,
    um.nome_usuario AS nome_usuario_musico,
    um.email AS email_musico
FROM agendamento ag
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
JOIN servico s ON ag.id_servico = s.id
JOIN contratante c ON ag.id_contratante = c.id
JOIN usuario u ON c.id = u.id
WHERE (
    s.nome LIKE ? 
    OR u.nome LIKE ? 
    OR u.sobrenome LIKE ? 
    OR um.nome LIKE ? 
    OR um.sobrenome LIKE ?
)
ORDER BY ag.id
LIMIT ? OFFSET ?;
"""

SQL_SELECT_AGENDAMENTO = """
SELECT 
    ag.id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico,
    s.nome AS nome_servico, ag.descricao, ag.valor, ag.data_hora, ag.taxa_aprovacao, ag.aprovado,
    u.nome AS nome_contratante,
    u.sobrenome AS sobrenome_contratante,
    u.nome_usuario AS nome_usuario_contratante,
    u.email AS email_contratante,
    um.nome AS nome_musico,
    um.sobrenome AS sobrenome_musico,
    um.nome_usuario AS nome_usuario_musico,
    um.email AS email_musico
FROM agendamento ag
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
JOIN servico s ON ag.id_servico = s.id
JOIN contratante c ON ag.id_contratante = c.id
JOIN usuario u ON c.id = u.id
ORDER BY ag.id;
"""

SQL_UPDATE_AGENDAMENTO = """
UPDATE agendamento
SET id_musico = ?,
    id_contratante = ?,
    id_agenda = ?,
    id_servico = ?,
    descricao = ?,
    valor = ?,
    data_hora = ?,
    taxa_aprovacao = ?,
    aprovado = ?
WHERE id = ?;
"""

SQL_SELECT_COUNT_AGENDAMENTO = """
SELECT COUNT(*) FROM agendamento;
"""

SQL_DELETE_AGENDAMENTO = """
DELETE FROM agendamento
WHERE id = ?;
"""
