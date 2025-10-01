SQL_CREATE_TABLE_FOTO = """
CREATE TABLE IF NOT EXISTS foto (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_galeria INTEGER NOT NULL,
    url TEXT NOT NULL,
    descricao TEXT NOT NULL,
    is_foto_aprovada BOOLEAN NOT NULL DEFAULT FALSE,
    data_upload TIMESTAMP DEFAULT (datetime('now','localtime')),
    FOREIGN KEY (id_galeria) REFERENCES galeria(id)
);
"""

SQL_INSERT_FOTO = """
INSERT INTO foto (id_galeria, url, descricao) 
VALUES (?, ?, ?);
"""

SQL_SELECT_FOTO_BY_ID = """
SELECT f.id, f.id_galeria, f.url, f.descricao, f.is_foto_aprovada,f.data_upload,
       g.id AS id_galeria, g.id_musico, g.nome AS nome_galeria, g.descricao AS descricao_galeria, g.data_criacao AS data_criacao_galeria,
       m.id AS id_musico, m.experiencia, u.id, u.nome AS nome_musico, u.sobrenome AS sobrenome_musico, u.email AS email_musico, u.nome_usuario AS nome_usuario_musico
FROM foto f
JOIN galeria g ON f.id_galeria = g.id
JOIN musico m ON g.id_musico = m.id
JOIN usuario u ON id_musico = u.id
WHERE f.id = ?;
"""

SQL_SELECT_FOTOS_APROVADAS_BY_GALERIA = """
SELECT f.id, f.id_galeria, f.url, f.descricao, f.is_foto_aprovada,f.data_upload,
       g.id AS id_galeria, g.id_musico, g.nome AS nome_galeria, g.descricao AS descricao_galeria, g.data_criacao AS data_criacao_galeria,
       m.id AS id_musico, m.experiencia, u.id, u.nome AS nome_musico, u.sobrenome AS sobrenome_musico, u.email AS email_musico, u.nome_usuario AS nome_usuario_musico
FROM foto f
JOIN galeria g ON f.id_galeria = g.id
JOIN musico m ON g.id_musico = m.id
JOIN usuario u ON id_musico = u.id
WHERE f.id_galeria = ? AND f.is_foto_aprovada = True;
"""

SQL_SELECT_FOTOS_DESAPROVADAS = """
SELECT f.id, f.id_galeria, f.url, f.descricao, f.is_foto_aprovada,f.data_upload,
       g.id AS id_galeria, g.id_musico, g.nome AS nome_galeria, g.descricao AS descricao_galeria, g.data_criacao AS data_criacao_galeria,
       m.id AS id_musico, m.experiencia, u.id, u.nome AS nome_musico, u.sobrenome AS sobrenome_musico, u.email AS email_musico, u.nome_usuario AS nome_usuario_musico
FROM foto f
JOIN galeria g ON f.id_galeria = g.id
JOIN musico m ON g.id_musico = m.id
JOIN usuario u ON id_musico = u.id
WHERE f.is_foto_aprovada = False;
"""

SQL_SELECT_FOTOS_DESAPROVADAS_BY_GALERIA = """
SELECT f.id, f.id_galeria, f.url, f.descricao, f.is_foto_aprovada,f.data_upload,
       g.id AS id_galeria, g.id_musico, g.nome AS nome_galeria, g.descricao AS descricao_galeria, g.data_criacao AS data_criacao_galeria,
       m.id AS id_musico, m.experiencia, u.id, u.nome AS nome_musico, u.sobrenome AS sobrenome_musico, u.email AS email_musico, u.nome_usuario AS nome_usuario_musico
FROM foto f
JOIN galeria g ON f.id_galeria = g.id
JOIN musico m ON g.id_musico = m.id
JOIN usuario u ON id_musico = u.id
WHERE f.is_foto_aprovada = False AND id_galeria = ?;
"""

SQL_SELECT_COUNT_FOTO = """
SELECT COUNT(*) FROM foto;
"""

SQL_SELECT_COUNT_FOTO_BY_GALERIA = """
SELECT COUNT(*) FROM foto
WHERE id_galeria = ? AND is_foto_aprovada = True;
"""

SQL_SELECT_FOTO = """
SELECT f.id, f.id_galeria, f.url, f.descricao, f.is_foto_aprovada,f.data_upload,
       g.id AS id_galeria, g.id_musico, g.nome AS nome_galeria, g.descricao AS descricao_galeria, g.data_criacao AS data_criacao_galeria,
       m.id AS id_musico, m.experiencia, u.id, u.nome AS nome_musico, u.sobrenome AS sobrenome_musico, u.email AS email_musico, u.nome_usuario AS nome_usuario_musico
FROM foto f
JOIN galeria g ON f.id_galeria = g.id
JOIN musico m ON g.id_musico = m.id
JOIN usuario u ON id_musico = u.id
ORDER BY f.id;
"""

SQL_UPDATE_FOTO = """
UPDATE foto
SET id_galeria = ?, url = ?, descricao = ?
WHERE id = ?;
"""

SQL_UPDATE_IS_FOTO_APROVADA = """
UPDATE foto
SET is_foto_aprovada = ?
WHERE id = ?;
"""

SQL_DELETE_FOTO = """
DELETE FROM foto
WHERE id = ?;
"""