SQL_CREATE_TABLE_AGENDA = """
CREATE TABLE IF NOT EXISTS agenda (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_musico INTEGER NOT NULL,
    data_hora DATETIME NOT NULL,
    disponivel BOOLEAN NOT NULL,
    FOREIGN KEY (id_musico) REFERENCES musico(id)
);
"""

SQL_INSERT_AGENDA = """
INSERT INTO agenda (id_musico, data_hora, disponivel) 
VALUES (?, ?, ?);
"""

SQL_SELECT_RANGE_AGENDA = """
SELECT a.id, a.id_musico, a.data_hora, a.disponivel,
       m.experiencia,
       u.id AS usuario_id,
       u.id_cidade, u.nome, u.sobrenome, u.nome_usuario,
       u.email, u.telefone, u.genero, u.data_nascimento,
       u.verificado, u.foto_perfil, u.foto_banner, u.descricao, u.data_cadastro
FROM agenda a
JOIN musico m ON a.id_musico = m.id
JOIN usuario u ON m.id = u.id
ORDER BY a.id
LIMIT ? OFFSET ?;
"""

SQL_SELECT_RANGE_BUSCA_AGENDA = """
SELECT a.id, a.id_musico, a.data_hora, a.disponivel,
       m.experiencia,
       u.id AS usuario_id,
       u.id_cidade, u.nome, u.sobrenome, u.nome_usuario,
       u.email, u.telefone, u.genero, u.data_nascimento,
       u.verificado, u.foto_perfil, u.foto_banner, u.descricao, u.data_cadastro
FROM agenda a
JOIN musico m ON a.id_musico = m.id
JOIN usuario u ON m.id = u.id
WHERE u.nome LIKE ?
ORDER BY u.nome
LIMIT ? OFFSET ?;
"""

SQL_SELECT_AGENDA_BY_ID = """
SELECT a.id, a.id_musico, a.data_hora, a.disponivel,
       m.experiencia,
       u.id AS usuario_id,
       u.id_cidade, u.nome, u.sobrenome, u.nome_usuario,
       u.email, u.telefone, u.genero, u.data_nascimento,
       u.verificado, u.foto_perfil, u.foto_banner, u.descricao, u.data_cadastro
FROM agenda a
JOIN musico m ON a.id_musico = m.id
JOIN usuario u ON m.id = u.id
WHERE a.id = ?;
"""

SQL_SELECT_AGENDA_BY_ID_MUSICO = """
SELECT a.id, a.id_musico, a.data_hora, a.disponivel,
       m.experiencia,
       u.id AS usuario_id,
       u.id_cidade, u.nome, u.sobrenome, u.nome_usuario,
       u.email, u.telefone, u.genero, u.data_nascimento,
       u.verificado, u.foto_perfil, u.foto_banner, u.descricao, u.data_cadastro
FROM agenda a
JOIN musico m ON a.id_musico = m.id
JOIN usuario u ON m.id = u.id
WHERE a.id_musico = ?;
"""

SQL_SELECT_AGENDA = """
SELECT a.id, a.id_musico, a.data_hora, a.disponivel,
       m.experiencia,
       u.id AS usuario_id,
       u.id_cidade, u.nome, u.sobrenome, u.nome_usuario,
       u.email, u.telefone, u.genero, u.data_nascimento,
       u.verificado, u.foto_perfil, u.foto_banner, u.descricao, u.data_cadastro
FROM agenda a
JOIN musico m ON a.id_musico = m.id
JOIN usuario u ON m.id = u.id
ORDER BY u.nome;
"""


SQL_SELECT_COUNT_AGENDA = """
SELECT COUNT(*) FROM agenda;
"""


SQL_UPDATE_AGENDA = """
UPDATE agenda
SET id_musico = ?, data_hora = ?, disponivel = ?
WHERE id = ?;
"""

SQL_DELETE_AGENDA = """
DELETE FROM agenda
WHERE id = ?;
"""
