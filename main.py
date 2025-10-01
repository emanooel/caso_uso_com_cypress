from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from fastapi.staticfiles import StaticFiles
from inserts.insert_cidades_ufs import insert_cidade_uf
import secrets
import uvicorn

#Rotas públicas
from routes.public.public_routes import router as public_router
from routes.public.auth_routes import router as auth_routes

#Rotas do usuario
from routes.usuario.usuario_contratacao_routes import router as usuario_contratacao_router
from routes.usuario.usuario_conversas_routes import router as usuario_conversas_router
from routes.usuario.usuario_perfil_routes import router as usuario_perfil_router


#Rotas do músico
from routes.musico.musico_agenda_routes import router as musico_agenda_router
from routes.musico.musico_categorias_routes import router as musico_categoria_router
from routes.musico.musico_contratacoes_routes import router as musico_contratacoes_router
from routes.musico.musico_galeria_routes import router as musico_galeria_router 
from routes.musico.musico_fotos_routes import router as musico_fotos_router

#Rotas contratante
from routes.contratante.contratante_contratacoes_routes import router as contratante_contratacoes_router
from routes.contratante.contratante_pagamento_routes import router as contratante_pagamento_router
from routes.contratante.contratante_aulas_routes import router as contratante_aulas_router

#Rotas adm
from routes.admin.adm_administradores_routes import router as adm_administradores_router
from routes.admin.adm_categorias_routes import router as adm_categorias_router
from routes.admin.adm_foto_router import router as adm_fotos_router
from routes.admin.adm_conta_routes import router as adm_conta_router
from routes.admin.adm_servicos_routes import router as adm_servicos_router


from data.agenda.agenda_repo import AgendaRepo as agenda_repo
from data.agendamento.agendamento_repo import AgendamentoRepo as agendamento_repo
from data.categoria.categoria_repo import CategoriaRepo as categoria_repo
from data.categoria_musico.cm_repo import CategoriaMusicoRepo as categoria_musico_repo
from data.contratacao.contratacao_repo import ContratacaoRepo as contratacao_repo
from data.contratante.contratante_repo import ContratanteRepo as contratante_repo
from data.foto.foto_repo import FotoRepo as foto_repo
from data.galeria.galeria_repo import GaleriaRepo as galeria_repo
from data.oferta_servico.os_repo import OfertaServicoRepo as oferta_servico_repo
from data.servico.servico_repo import ServicoRepo as servico_repo
from data.uf.uf_repo import UfRepo as uf_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.adm.adm_repo import AdmRepo as adm_repo
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.util.criar_admin import criar_admin_padrao



uf_repo.create_table()
cidade_repo.create_table()
usuario_repo.create_table()
adm_repo.create_table()
categoria_repo.create_table()
categoria_musico_repo.create_table()
musico_repo.create_table()
galeria_repo.create_table()
foto_repo.create_table()
servico_repo.create_table()
oferta_servico_repo.create_table()
contratante_repo.create_table()
agenda_repo.create_table()
agendamento_repo.create_table()
contratacao_repo.create_table()



SECRET_KEY = secrets.token_hex(32)
app = FastAPI()
app.add_middleware(
    SessionMiddleware, 
    secret_key=SECRET_KEY,
    max_age=3600,  
    same_site="lax",
    https_only=False 
)

app.mount("/static", StaticFiles(directory="static"), name="static")


criar_admin_padrao()
insert_cidade_uf()

app.include_router(public_router)
app.include_router(auth_routes)

app.include_router(musico_agenda_router)
app.include_router(musico_categoria_router)
app.include_router(musico_contratacoes_router)
app.include_router(musico_galeria_router)
app.include_router(musico_fotos_router)

app.include_router(usuario_contratacao_router)
app.include_router(usuario_conversas_router)
app.include_router(usuario_perfil_router)


app.include_router(contratante_contratacoes_router)
app.include_router(contratante_pagamento_router)
app.include_router(contratante_aulas_router)

app.include_router(adm_administradores_router)
app.include_router(adm_categorias_router)
app.include_router(adm_fotos_router)
app.include_router(adm_conta_router)
app.include_router(adm_servicos_router)

# Criar depois a tabela nova: moderação
# id
# id admin
# id usuario
# tipo moderacao
# data
# visualizado
# resposta

if __name__ == "__main__": 
    uvicorn.run("main:app", host="192.168.3.252", port=8000, reload=True)