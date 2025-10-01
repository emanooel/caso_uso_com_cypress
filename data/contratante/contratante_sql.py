SQL_CREATE_TABLE_CONTRATANTE = """
CREATE TABLE IF NOT EXISTS contratante (
    id INTEGER PRIMARY KEY,
    nota FLOAT,
    numero_contratacoes,
    FOREIGN KEY (id) REFERENCES usuario(id)
);
"""

SQL_INSERT_CONTRATANTE = """
INSERT INTO contratante (id, nota, numero_contratacoes) 
VALUES (?, ?, ?);
"""

SQL_SELECT_RANGE_CONTRATANTE = """
SELECT c.id, c.nota, c.numero_contratacoes,
       u.nome, u.sobrenome, 
       u.nome_usuario, u.senha, u.email,
       u.cpf, u.telefone, u.genero, u.logradouro, 
       u.numero, u.bairro, u.complemento, 
       u.cep, u.data_nascimento, u.verificado, u.data_cadastro,
       u.id_cidade, ci.nome AS nome_cidade, 
       ci.id_uf, uf.nome AS nome_uf
FROM contratante c
JOIN usuario u ON c.id = u.id
LEFT JOIN cidade ci ON u.id_cidade = ci.id
LEFT JOIN uf ON ci.id_uf = uf.id
ORDER BY c.id
LIMIT ? OFFSET ?;
"""

SQL_SELECT_RANGE_BUSCA_CONTRATANTE = """
SELECT c.id, c.nota, c.numero_contratacoes,
       u.nome, u.sobrenome, 
       u.nome_usuario, u.senha, u.email,
       u.cpf, u.telefone, u.genero, u.logradouro, 
       u.numero, u.bairro, u.complemento, 
       u.cep, u.data_nascimento, u.verificado, u.data_cadastro,
       u.id_cidade, ci.nome AS nome_cidade, 
       ci.id_uf, uf.nome AS nome_uf
FROM contratante c
JOIN usuario u ON c.id = u.id
LEFT JOIN cidade ci ON u.id_cidade = ci.id
LEFT JOIN uf ON ci.id_uf = uf.id
WHERE u.nome LIKE ? OR u.sobrenome LIKE ?
ORDER BY u.nome
LIMIT ? OFFSET ?;
"""

SQL_SELECT_CONTRATANTE_BY_ID = """
SELECT c.id, c.nota, c.numero_contratacoes,
       u.nome, u.sobrenome, 
       u.nome_usuario, u.senha, u.email,
       u.cpf, u.telefone, u.genero, u.logradouro, 
       u.numero, u.bairro, u.complemento, 
       u.cep, u.data_nascimento, u.verificado, u.data_cadastro,
       u.id_cidade, ci.nome AS nome_cidade, 
       ci.id_uf, uf.nome AS nome_uf
FROM contratante c
JOIN usuario u ON c.id = u.id
LEFT JOIN cidade ci ON u.id_cidade = ci.id
LEFT JOIN uf ON ci.id_uf = uf.id
WHERE c.id = ?;
"""

SQL_SELECT_COUNT_CONTRATANTE = """
SELECT COUNT(*) FROM contratante;
"""

SQL_SELECT_CONTRATANTE = """
SELECT c.id, c.nota, c.numero_contratacoes,
       u.nome, u.sobrenome, 
       u.nome_usuario, u.senha, u.email,
       u.cpf, u.telefone, u.genero, u.logradouro, 
       u.numero, u.bairro, u.complemento, 
       u.cep, u.data_nascimento, u.verificado, u.data_cadastro,
       u.id_cidade, ci.nome AS nome_cidade, 
       ci.id_uf, uf.nome AS nome_uf
FROM contratante c
JOIN usuario u ON c.id = u.id
LEFT JOIN cidade ci ON u.id_cidade = ci.id
LEFT JOIN uf ON ci.id_uf = uf.id
ORDER BY u.nome;
"""

SQL_UPDATE_CONTRATANTE = """
UPDATE contratante
SET nota = ?, numero_contratacoes = ?
WHERE id = ?;
"""

SQL_DELETE_CONTRATANTE = """
DELETE FROM contratante
WHERE id = ?;
"""
