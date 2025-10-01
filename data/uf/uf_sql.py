SQL_CREATE_TABLE_UF = """
CREATE TABLE IF NOT EXISTS uf (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    sigla VARCHAR(2) NOT NULL
);
"""

SQL_INSERT_UF = """
INSERT INTO uf (nome, sigla) 
VALUES (?, ?);
"""

SQL_SELECT_UF_BY_ID = """
SELECT id, nome, sigla
FROM uf
WHERE id = ?;
"""

SQL_SELECT_COUNT_UF = """
SELECT COUNT(*) FROM uf;
"""

SQL_SELECT_UF = """
SELECT id, nome, sigla
FROM uf
ORDER BY nome;
"""

SQL_SELECT_UF_BY_NAME = """
SELECT id, nome, sigla
FROM uf
WHERE nome = ? COLLATE NOCASE;
"""

SQL_UPDATE_UF = """
UPDATE uf   
SET nome = ?, sigla = ?
WHERE id = ?;
"""

SQL_DELETE_UF = """
DELETE FROM uf
WHERE id = ?;
"""