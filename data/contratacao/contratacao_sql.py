SQL_CREATE_TABLE_CONTRATACAO = """
CREATE TABLE IF NOT EXISTS contratacao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_agendamento INTEGER NOT NULL,
    data_hora DATETIME NOT NULL,
    valor REAL NOT NULL,
    status_pagamento TEXT NOT NULL,
    nota FLOAT,
    comentario TEXT,
    autor TEXT,
    FOREIGN KEY (id_agendamento) REFERENCES agendamento(id)
);
"""

SQL_INSERT_CONTRATACAO = """
INSERT INTO contratacao (id_agendamento, data_hora, valor, status_pagamento, nota, comentario, autor)
VALUES (?, ?, ?, ?, ?, ?, ?);
"""

SQL_SELECT_CONTRATACAO_BY_ID = """
SELECT c.id, c.id_agendamento, c.data_hora, c.valor, c.status_pagamento, c.nota, c.comentario, c.autor,
       ag.id AS agendamento_id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico, ag.descricao,
       ag.valor AS agendamento_valor, ag.data_hora AS agendamento_data_hora, ag.taxa_aprovacao, ag.aprovado,
       um.nome AS nome_musico, um.sobrenome AS sobrenome_musico, um.nome_usuario AS nome_usuario_musico,
       um.email AS email_musico, um.id_cidade AS id_cidade_musico, um.cpf AS cpf_musico, um.telefone AS telefone_musico,
       uc.nome AS nome_contratante, uc.sobrenome AS sobrenome_contratante, uc.nome_usuario AS nome_usuario_contratante,
       uc.email AS email_contratante, uc.id_cidade AS id_cidade_contratante, uc.cpf AS cpf_contratante, uc.telefone AS telefone_contratante,
       ct.nota AS contratante_nota, ct.numero_contratacoes AS contratante_numero_contratacoes,
       cm.nome AS cidade_nome_musico, ufm.nome AS uf_nome_musico,
       cc.nome AS cidade_nome_contratante, ufc.nome AS uf_nome_contratante
FROM contratacao c
JOIN agendamento ag ON c.id_agendamento = ag.id
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
LEFT JOIN cidade cm ON um.id_cidade = cm.id
LEFT JOIN uf ufm ON cm.id_uf = ufm.id
JOIN contratante ct ON ag.id_contratante = ct.id
JOIN usuario uc ON ct.id = uc.id
LEFT JOIN cidade cc ON uc.id_cidade = cc.id
LEFT JOIN uf ufc ON cc.id_uf = ufc.id
WHERE c.id = ?;
"""

SQL_SELECT_RANGE_CONTRATACAO = """
SELECT c.id, c.id_agendamento, c.data_hora, c.valor, c.status_pagamento, c.nota, c.comentario, c.autor,
       ag.id AS agendamento_id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico, ag.descricao,
       ag.valor AS agendamento_valor, ag.data_hora AS agendamento_data_hora, ag.taxa_aprovacao, ag.aprovado,
       um.nome AS nome_musico, um.sobrenome AS sobrenome_musico, um.nome_usuario AS nome_usuario_musico,
       um.email AS email_musico, um.id_cidade AS id_cidade_musico, um.cpf AS cpf_musico, um.telefone AS telefone_musico,
       uc.nome AS nome_contratante, uc.sobrenome AS sobrenome_contratante, uc.nome_usuario AS nome_usuario_contratante,
       uc.email AS email_contratante, uc.id_cidade AS id_cidade_contratante, uc.cpf AS cpf_contratante, uc.telefone AS telefone_contratante,
       ct.nota AS contratante_nota, ct.numero_contratacoes AS contratante_numero_contratacoes,
       cm.nome AS cidade_nome_musico, ufm.nome AS uf_nome_musico,
       cc.nome AS cidade_nome_contratante, ufc.nome AS uf_nome_contratante
FROM contratacao c
JOIN agendamento ag ON c.id_agendamento = ag.id
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
LEFT JOIN cidade cm ON um.id_cidade = cm.id
LEFT JOIN uf ufm ON cm.id_uf = ufm.id
JOIN contratante ct ON ag.id_contratante = ct.id
JOIN usuario uc ON ct.id = uc.id
LEFT JOIN cidade cc ON uc.id_cidade = cc.id
LEFT JOIN uf ufc ON cc.id_uf = ufc.id
ORDER BY c.id
LIMIT ? OFFSET ?;
"""

SQL_SELECT_RANGE_BUSCA_CONTRATACAO = """
SELECT c.id, c.id_agendamento, c.data_hora, c.valor, c.status_pagamento, c.nota, c.comentario, c.autor,
       ag.id AS agendamento_id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico, ag.descricao,
       ag.valor AS agendamento_valor, ag.data_hora AS agendamento_data_hora, ag.taxa_aprovacao, ag.aprovado,
       um.nome AS nome_musico, um.sobrenome AS sobrenome_musico, um.nome_usuario AS nome_usuario_musico,
       um.email AS email_musico, um.id_cidade AS id_cidade_musico, um.cpf AS cpf_musico, um.telefone AS telefone_musico,
       uc.nome AS nome_contratante, uc.sobrenome AS sobrenome_contratante, uc.nome_usuario AS nome_usuario_contratante,
       uc.email AS email_contratante, uc.id_cidade AS id_cidade_contratante, uc.cpf AS cpf_contratante, uc.telefone AS telefone_contratante,
       ct.nota AS contratante_nota, ct.numero_contratacoes AS contratante_numero_contratacoes,
       cm.nome AS cidade_nome_musico, ufm.nome AS uf_nome_musico,
       cc.nome AS cidade_nome_contratante, ufc.nome AS uf_nome_contratante
FROM contratacao c
JOIN agendamento ag ON c.id_agendamento = ag.id
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
LEFT JOIN cidade cm ON um.id_cidade = cm.id
LEFT JOIN uf ufm ON cm.id_uf = ufm.id
JOIN contratante ct ON ag.id_contratante = ct.id
JOIN usuario uc ON ct.id = uc.id
LEFT JOIN cidade cc ON uc.id_cidade = cc.id
LEFT JOIN uf ufc ON cc.id_uf = ufc.id
WHERE (
    nome_musico LIKE ? OR
    sobrenome_musico LIKE ? OR
    nome_contratante LIKE ? OR
    sobrenome_contratante LIKE ?
    )
ORDER BY c.id
LIMIT ? OFFSET ?;
"""

SQL_SELECT_COUNT_CONTRATACAO = """
SELECT COUNT(*) FROM contratacao;
"""

SQL_SELECT_CONTRATACAO = """
SELECT c.id, c.id_agendamento, c.data_hora, c.valor, c.status_pagamento, c.nota, c.comentario, c.autor,
       ag.id AS agendamento_id, ag.id_musico, ag.id_contratante, ag.id_agenda, ag.id_servico, ag.descricao,
       ag.valor AS agendamento_valor, ag.data_hora AS agendamento_data_hora, ag.taxa_aprovacao, ag.aprovado,
       um.nome AS nome_musico, um.sobrenome AS sobrenome_musico, um.nome_usuario AS nome_usuario_musico,
       um.email AS email_musico, um.id_cidade AS id_cidade_musico, um.cpf AS cpf_musico, um.telefone AS telefone_musico,
       uc.nome AS nome_contratante, uc.sobrenome AS sobrenome_contratante, uc.nome_usuario AS nome_usuario_contratante,
       uc.email AS email_contratante, uc.id_cidade AS id_cidade_contratante, uc.cpf AS cpf_contratante, uc.telefone AS telefone_contratante,
       ct.nota AS contratante_nota, ct.numero_contratacoes AS contratante_numero_contratacoes,
       cm.nome AS cidade_nome_musico, ufm.nome AS uf_nome_musico,
       cc.nome AS cidade_nome_contratante, ufc.nome AS uf_nome_contratante
FROM contratacao c
JOIN agendamento ag ON c.id_agendamento = ag.id
JOIN musico m ON ag.id_musico = m.id
JOIN usuario um ON m.id = um.id
LEFT JOIN cidade cm ON um.id_cidade = cm.id
LEFT JOIN uf ufm ON cm.id_uf = ufm.id
JOIN contratante ct ON ag.id_contratante = ct.id
JOIN usuario uc ON ct.id = uc.id
LEFT JOIN cidade cc ON uc.id_cidade = cc.id
LEFT JOIN uf ufc ON cc.id_uf = ufc.id
ORDER BY c.id;
"""

SQL_UPDATE_CONTRATACAO = """
UPDATE contratacao
SET id_agendamento = ?,
    data_hora = ?,
    valor = ?,
    status_pagamento = ?,
    nota = ?,
    comentario = ?,
    autor = ?
WHERE id = ?;
"""

SQL_DELETE_CONTRATACAO = """
DELETE FROM contratacao
WHERE id = ?;
"""