import os
import re
from pathlib import Path
from fastapi import APIRouter, File, Form, Query, Request, UploadFile, status
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from data.galeria.galeria_repo import GaleriaRepo as galeria_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.uf.uf_repo import UfRepo as uf_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.foto.foto_repo import FotoRepo as foto_repo
from data.util.auth_decorator import criar_sessao, requer_autenticacao
import secrets
from PIL import Image
from data.util.foto_util import obter_path_capa_galeria
from data.util.validacao_util import validar_usuario
from urllib.parse import quote


router = APIRouter(prefix="/perfil")
templates = Jinja2Templates(directory="templates")

@router.get("/")
@requer_autenticacao()
async def get_perfil_usuario(request: Request, usuario_logado:dict = None):
    perfil_usuario = usuario_repo.get_by_id(usuario_logado['id'])
    galerias = galeria_repo.get_by_id_musico(usuario_logado['id'])
    for galeria in galerias:
        galeria.quantidade_fotos = foto_repo.count_by_galeria(id_galeria=galeria.id)
        galeria.capa = obter_path_capa_galeria(id_galeria=galeria.id)
    response = templates.TemplateResponse(
        "/usuario/perfil.html",
        {
            "request": request, 
            "perfil_usuario": perfil_usuario,
            "galerias": galerias,
        }
    )
    return response

@router.get("/alterar-dados")
@requer_autenticacao()
async def get_alterar_dados_usuario(request: Request ,mensagem: str | None = Query(None), tipo_msg: str = Query("info"), usuario_logado: dict = None):
    dados_usuario = usuario_repo.get_by_id(usuario_logado['id'])
    print(dados_usuario)
    ufs = uf_repo.get_all()
    response = templates.TemplateResponse(
        "/usuario/alterar_dados.html",
        {
            "request": request, 
            "dados_usuario": dados_usuario,
            "mensagem": mensagem,
            "tipo_msg": tipo_msg,
            "ufs": ufs
        }
    )
    return response

@router.post("/alterar-dados")
@requer_autenticacao()
async def post_alterar_dados_usuario(
    request: Request,
    usuario_logado: dict = None,
    nome: str = Form(...),
    sobrenome: str = Form(...),
    nome_usuario: str = Form(...),
    email: str = Form(...),
    cpf: str = Form(None),
    telefone: str = Form(None),
    data_nascimento: str = Form(None),
    genero: str = Form(None),
    cep: str = Form(None),
    logradouro: str = Form(None),
    numero: str = Form(None),
    bairro: str = Form(None),
    cidade: str = Form(None),
    estado: str = Form(None),
    complemento: str = Form(None),
    descricao: str = Form(None),
    categorias: str = Form(None),
):
    generos = { "1": "Masculino", "2": "Feminino", "3": "Outro", "4": "Prefiro não informar", }
    cidades = cidade_repo.get_all()
    errors = validar_usuario(
        nome, sobrenome, nome_usuario, email, cpf, data_nascimento,
        telefone, genero, logradouro, cidade, numero, bairro,
        complemento, cep,
        usuarios=usuario_repo.get_all(),
        cidades=cidades, usuario_id=usuario_logado['id']
    )
    
    if errors:
        # Evita passar espaços na query string
        mensagens = " | ".join(errors.values())
        return RedirectResponse(
            url=f"/perfil/alterar-dados?mensagem={quote(mensagens)}&tipo_msg=danger",
            status_code=status.HTTP_303_SEE_OTHER
        )

    dados_atuais_usuario = usuario_repo.get_by_id(usuario_logado['id'])
    dados_atuais_usuario.nome = nome
    dados_atuais_usuario.sobrenome = sobrenome
    dados_atuais_usuario.nome_usuario = nome_usuario
    dados_atuais_usuario.email = email
    dados_atuais_usuario.cpf = None if not cpf else cpf
    dados_atuais_usuario.telefone = None if not telefone else telefone
    dados_atuais_usuario.data_nascimento = None if not data_nascimento else data_nascimento
    dados_atuais_usuario.genero = None if not genero else generos.get(genero)
    dados_atuais_usuario.cep = None if not cep else cep
    dados_atuais_usuario.logradouro = None if not logradouro else logradouro
    dados_atuais_usuario.numero = None if not numero else numero
    dados_atuais_usuario.bairro = None if not bairro else bairro
    dados_atuais_usuario.complemento = None if not complemento else complemento
    dados_atuais_usuario.descricao = None if not descricao else descricao
    dados_atuais_usuario.categorias = None if not categorias else categorias
    
    if cidade:
        id_cidade = dados_atuais_usuario.id_cidade.id
        '''
        OBS: OS IF'S NÃO ESTÃO JUNTOS PARA MANTER ID_CIDADE COMO INT QUANDO, SIMULTANEAMENTE: 
        1 - ID_CIDADE NÃO FOR NONE, OU SEJA, O USUÁRIO TER UMA CIDADE EM SEU REGISTRO;
        2 - O USUÁRIO NÃO ALTERAR A CIDADE;
        DESSA FORMA, EVITAR-SE À QUE ID_CIDADE SEJA PASSADA COMO UM OBJETO CIDADE.
        '''
        if cidade != dados_atuais_usuario.id_cidade.nome:
            if cidade and not estado or estado and not cidade:
                return RedirectResponse(
                url="/perfil/alterar-dados?mensagem=Preencha a cidade e o estado&tipo_msg=warning", 
                status_code=status.HTTP_303_SEE_OTHER
                )
            if cidade != dados_atuais_usuario.id_cidade.nome:
                for c in cidades:
                    if c.nome.lower() == cidade.lower() and c.id_uf.id == estado:
                        id_cidade = c.id
                        break
                if id_cidade == dados_atuais_usuario.id_cidade.id:
                    return RedirectResponse(
                    url="/perfil/alterar-dados?mensagem=Cidade não encontrada&tipo_msg=danger", 
                    status_code=status.HTTP_303_SEE_OTHER
                    )
                dados_atuais_usuario.id_cidade = id_cidade
                    
    dados_atuais_usuario.id_cidade = id_cidade
    atualizacao = usuario_repo.update(dados_atuais_usuario)
    if atualizacao:
        usuario_logado.update({
            "nome": nome,
            "sobrenome": sobrenome,
            "nome_usuario": nome_usuario,
            "email": email,
        })
        return RedirectResponse(
            url="/perfil/alterar-dados?mensagem=Dados atualizados com sucesso&tipo_msg=success", 
            status_code=status.HTTP_303_SEE_OTHER
        )
    else:
        return RedirectResponse(
            url="/perfil/alterar-dados?mensagem=Ocorreu um erro ao tentar atualizar os dados.&tipo_msg=danger", 
            status_code=status.HTTP_303_SEE_OTHER
        )
        

@router.get("/alterar-foto")
@requer_autenticacao()
async def get_alterar_foto_perfil(request: Request, usuario_logado:dict = None):
    response = templates.TemplateResponse(
        "/usuario/alterar_foto_perfil.html",
        {
            "request": request, 
        }
    )
    return response
    
@router.post("/alterar-foto")
@requer_autenticacao()
async def post_alterar_foto_perfil(
    request: Request, 
    foto_perfil: UploadFile = File(...),
    usuario_logado:dict = None):
     # 1. Validar tipo de arquivo
    tipos_permitidos = ["image/jpeg", "image/png", "image/jpg"]
    if foto_perfil.content_type not in tipos_permitidos:
        return RedirectResponse("/perfil?erro=tipo_invalido", status.HTTP_303_SEE_OTHER)

    # 2. Criar diretório se não existir
    upload_dir = "static/img/usuarios/perfis"
    os.makedirs(upload_dir, exist_ok=True)

    # 3. Gerar nome único para evitar conflitos
    extensao = foto_perfil.filename.split(".")[-1]
    nome_arquivo = f"{usuario_logado['id']}P_{secrets.token_hex(8)}.{extensao}"
    caminho_arquivo = os.path.join(upload_dir, nome_arquivo)

    # 4. Salvar arquivo no sistema
    try:
        conteudo = await foto_perfil.read()  # ← Lê conteúdo do arquivo
        with open(caminho_arquivo, "wb") as f:
            f.write(conteudo)

        # 5. Salvar caminho no banco de dados
        caminho_relativo = f"/static/img/usuarios/perfis/{nome_arquivo}"
        usuario_repo.update_foto_perfil(usuario_logado['id'], caminho_relativo)

        # 6. Atualizar sessão do usuário
        usuario_logado['foto_perfil'] = caminho_relativo
        criar_sessao(request, usuario_logado)

    except Exception as e:
        return RedirectResponse("/perfil?erro=upload_falhou", status.HTTP_303_SEE_OTHER)

    return RedirectResponse("/perfil?foto_sucesso=1", status.HTTP_303_SEE_OTHER)
    
@router.get("/alterar-banner")
@requer_autenticacao()
async def get_alterar_foto_banner(request: Request, usuario_logado:dict = None):
    response = templates.TemplateResponse(
        "/usuario/alterar_foto_banner.html",
        {
            "request": request, 
        }
    )
    return response

@router.post("/alterar-banner")
@requer_autenticacao()
async def post_alterar_foto_banner(
    request: Request, 
    foto_banner: UploadFile = File(...),
    usuario_logado: dict = None
):
    # 1. Validar tipo de arquivo
    tipos_permitidos = ["image/jpeg", "image/png", "image/jpg"]
    if foto_banner.content_type not in tipos_permitidos:
        return RedirectResponse("/perfil?erro=tipo_invalido", status.HTTP_303_SEE_OTHER)

    # 2. Criar diretório se não existir
    upload_dir = "static/img/usuarios/perfis"
    os.makedirs(upload_dir, exist_ok=True)

    # 3. Gerar nome único
    extensao = foto_banner.filename.split(".")[-1]
    nome_arquivo = f"{usuario_logado['id']}B_{secrets.token_hex(8)}.{extensao}"
    caminho_arquivo = os.path.join(upload_dir, nome_arquivo)

    try:
        # 1. Ler arquivo em memória
        conteudo = await foto_banner.read()

        # 2. Abrir imagem com PIL
        from io import BytesIO
        img = Image.open(BytesIO(conteudo))

        # 3. Converter para RGB se necessário
        if img.mode != 'RGB':
            img = img.convert('RGB')

        largura, altura = img.size

        # 4. Validar tamanho mínimo (ex: 900x300)
        if largura < 900 or altura < 300:
            return RedirectResponse("/perfil?erro=imagem_pequena", status.HTTP_303_SEE_OTHER)

        # 5. Ajustar proporção para 3:1
        proporcao_alvo = 3 / 1  
        proporcao_img = largura / altura

        if proporcao_img > proporcao_alvo:
            # Imagem mais larga → cortar laterais
            nova_largura = int(altura * proporcao_alvo)
            offset = (largura - nova_largura) // 2
            box = (offset, 0, offset + nova_largura, altura)
        else:
            # Imagem mais alta → cortar em cima/baixo
            nova_altura = int(largura / proporcao_alvo)
            offset = (altura - nova_altura) // 2
            box = (0, offset, largura, offset + nova_altura)

        img = img.crop(box)

        # ⚠️ sem resize → deixa responsivo no CSS
        img.save(caminho_arquivo, "JPEG", quality=85, optimize=True)
        
        # Excluir banner antigo
        banner_atual = usuario_repo.get_by_id(usuario_logado['id']).foto_banner
        if banner_atual:
            # garantir que é caminho local (começa com /static)
            banner_path = Path(banner_atual.lstrip("/"))
            if banner_path.exists():
                try:
                    banner_path.unlink()  # remove o arquivo
                except Exception as e:
                    print(f"Erro ao excluir banner antigo: {e}")
                    
        # 6. Atualizar no banco
        caminho_relativo = f"/static/img/usuarios/perfis/{nome_arquivo}"
        usuario_repo.update_foto_banner(usuario_logado['id'], caminho_relativo)

    except Exception as e:
        return RedirectResponse("/perfil?erro=upload_falhou", status.HTTP_303_SEE_OTHER)

    return RedirectResponse("/perfil?foto_sucesso=1", status.HTTP_303_SEE_OTHER)

@router.get("/alterar-senha")
@requer_autenticacao()
async def get_alterar_senha_usuario(request: Request,  usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/usuario/alterar_senha.html",
        {
            "request": request, 
            "usuario": usuario
        }
    )
    return response

@router.get("/encerrar-conta")
@requer_autenticacao()
async def get_encerrar_conta_usuario(request: Request,usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/usuario/encerrar_conta.html",
        {
            "request": request, 
            "usuario": usuario
        }
    )
    return response

