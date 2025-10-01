from data.util.security import criar_hash_senha
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.adm.adm_repo import AdmRepo as adm_repo
from data.usuario.usuario_model import Usuario

def criar_admin_padrao():
    """Cria um usuário administrador padrão se não existir"""
    
    # Verificar se já existe algum admin
    admins = usuario_repo.get_by_tipo_usuario("administrador")
    if not admins:
        # Criar admin padrão
        senha_hash = criar_hash_senha("admin123")
        admin = Usuario(
            id=0,
            id_cidade=None,
            nome="Administrador",
            sobrenome="Master",
            nome_usuario="administrador",
            senha=senha_hash,
            email="admin@admin.com",
            cpf=None,
            telefone=None,
            genero=None,
            logradouro=None,
            numero=None,
            bairro=None,
            complemento=None,
            cep=None,
            data_nascimento=None,
            tipo_usuario="administrador",
            foto_perfil=None,
            foto_banner=None,
            descricao=None,
            verificado=False,
            token_redefinicao=None,
            token_expiracao=None,
            data_cadastro=None
        ) 
        try:
            adm_id = usuario_repo.insert(admin)
            adm_repo.insert(adm_id)
            print("Admin padrão criado com sucesso!")
            print("E-mail: admin@admin.com")
            print("Senha: admin123")
            print("IMPORTANTE: Altere a senha após o primeiro login!")
            return True
        except Exception as e:
            return False
    return False

if __name__ == "__main__":
    criar_admin_padrao()