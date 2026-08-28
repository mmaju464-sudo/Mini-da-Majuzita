import sqlite3


# ==========================================
# NOMES DOS BANCOS
# ==========================================

BANCO_PRODUTOS = "produtos.db"
BANCO_PESSOAS = "pessoas.db"


# ==========================================
# BANCO DE PRODUTOS
# ==========================================

def conectar():
    """
    Conecta ao banco de produtos.

    Essa função continua com o mesmo nome
    para não quebrar produtos.py,
    lista_produtos.py e editar_produto.py.
    """
    return sqlite3.connect(BANCO_PRODUTOS)


def criar_tabela_produtos():
    """
    Cria a tabela de produtos caso ela não exista.
    """

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()


# ==========================================
# BANCO DE PESSOAS
# ==========================================

def conectar_pessoas():
    """
    Conecta ao banco de pessoas.
    """
    return sqlite3.connect(BANCO_PESSOAS)


def criar_tabela_pessoas():
    """
    Cria a tabela de pessoas caso ela não exista.
    """

    conexao = conectar_pessoas()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pessoas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_completo TEXT NOT NULL,
            tipo_documento TEXT NOT NULL,
            documento TEXT NOT NULL,
            email TEXT NOT NULL,
            celular TEXT NOT NULL,
            cep TEXT NOT NULL,
            logradouro TEXT NOT NULL,
            numero TEXT NOT NULL,
            complemento TEXT,
            bairro TEXT NOT NULL,
            cidade TEXT NOT NULL,
            estado TEXT NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()


# ==========================================
# CRIAR OS DOIS BANCOS
# ==========================================

def criar_banco():
    """
    Cria as tabelas dos produtos e das pessoas.
    """

    criar_tabela_produtos()
    criar_tabela_pessoas()


# ==========================================
# TESTE
# ==========================================

if __name__ == "__main__":

    criar_banco()

    print("Banco de produtos criado/verificado!")
    print("Banco de pessoas criado/verificado!")
    print("Tudo certo!")