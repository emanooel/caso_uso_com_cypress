import os
from PIL import Image
from typing import List, Optional

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

def obter_diretorio_galeria(galeria_id: int) -> str:
    """
    Retorna o caminho do diretório de fotos de uma galeria
       Args:
            galeria_id: id da galeria do usuário.
            usuario_id: id do usuário músico.
    """
    codigo_galeria = f"{galeria_id:06d}"
    # Usar caminho relativo ao diretório atual
    import os
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return os.path.join(base_dir, "static", "img", "usuarios", "galerias", codigo_galeria)

def criar_diretorio_galeria(galeria_id: int) -> bool:
    """Cria o diretório de fotos da galeria se não existir"""
    try:
        diretorio = obter_diretorio_galeria(galeria_id)
        os.makedirs(diretorio, exist_ok=True)
        return True
    except:
        return False
     
def obter_proximo_numero(galeria_id: int) -> int:
    """Retorna o próximo número sequencial disponível para uma nova foto"""
    codigo_produto = f"{galeria_id:06d}"
    diretorio = obter_diretorio_galeria(galeria_id)

    if not os.path.exists(diretorio):
        return 1

    numeros = []
    arquivos = os.listdir(diretorio)

    for arquivo in arquivos:
        if arquivo.startswith(codigo_produto) and arquivo.endswith('.jpg'):
            # Extrair número do arquivo (XXXXXX-NNN.jpg)
            try:
                numero_str = arquivo.split('-')[1].split('.')[0]
                numeros.append(int(numero_str))
            except:
                continue

    if not numeros:
        return 1

    return max(numeros) + 1

def processar_imagem(arquivo, caminho_destino: str) -> bool:
    """
    Processa uma imagem: corta para quadrado, redimensiona e salva como JPG
    """
    try:
        # 1. Abrir a imagem
        img = Image.open(arquivo)

        # 2. Converter para RGB se necessário (para salvar como JPG)
        if img.mode != 'RGB':
            img = img.convert('RGB')

        # 3. Cortar para quadrado (centro da imagem)
        largura, altura = img.size
        tamanho = min(largura, altura)  # ← Usa o menor lado

        # Calcula coordenadas para corte centralizado
        left = (largura - tamanho) // 2
        top = (altura - tamanho) // 2
        right = left + tamanho
        bottom = top + tamanho

        img = img.crop((left, top, right, bottom))  # ← Corta para quadrado

        # 4. Redimensionar para tamanho padrão
        img = img.resize((800, 800), Image.Resampling.LANCZOS)

        # 5. Criar diretório se não existir
        os.makedirs(os.path.dirname(caminho_destino), exist_ok=True)

        # 6. Salvar como JPG com qualidade otimizada
        img.save(caminho_destino, 'JPEG', quality=85, optimize=True)

        return True
    except Exception as e:
        print(f"Erro ao processar imagem: {e}")
        return False

def salvar_nova_foto_galeria(galeria_id: int, arquivo, como_principal: bool = False) -> bool:
    """Salva uma nova foto do produto"""
    criar_diretorio_galeria(galeria_id)
    codigo_galeria = f"{galeria_id:06d}"


    numero = obter_proximo_numero(galeria_id)

    # Gerar caminho do arquivo
    caminho_destino = f"{obter_diretorio_galeria(galeria_id)}/{codigo_galeria}-{numero:03d}.jpg"
    
     # Extrair a parte a partir de "static"
    idx = caminho_destino.lower().find("static")
    caminho_relativo = "/" + caminho_destino[idx:].replace("\\", "/")

    
    return (processar_imagem(arquivo, caminho_destino), caminho_relativo)

def excluir_foto_galeria(caminho_foto: str) -> bool:
    """Remove uma foto específica e reordena as restantes"""

    if caminho_foto.startswith("/"):
        caminho_foto = caminho_foto[1:]
        
    caminho_absoluto = os.path.abspath(caminho_foto)
    if os.path.exists(caminho_absoluto):
        try:
            os.remove(caminho_absoluto)
            return True
        except:
            return False

def salvar_capa_galeria(id_galeria: int, arquivo=None) -> bool:
    diretorio_capa = f"{obter_diretorio_galeria(id_galeria)}/capa"
    codigo_galeria = f"{id_galeria:06d}"
    caminho_destino = f"{diretorio_capa}/{codigo_galeria}-capa.jpg"
    if os.path.exists(caminho_destino):
        try:
            os.remove(caminho_destino)
            return processar_imagem(arquivo, caminho_destino)
        except Exception as e:
            print(f"Erro ao remover capa existente: {e}")
            return False
    return processar_imagem(arquivo, caminho_destino)

def obter_path_capa_galeria(id_galeria:int) -> Optional[str]:
    codigo_galeria = f"{id_galeria:06d}"
    path_capa = f"{obter_diretorio_galeria(id_galeria)}/capa/{codigo_galeria}-capa.jpg"
    if os.path.exists(path_capa):
        # Extrair a parte a partir de "static"
        idx = path_capa.lower().find("static")
        caminho_relativo = "/" + path_capa[idx:].replace("\\", "/") 
        return caminho_relativo
    return "/static/img/icone_padrao_galeria.svg"
     

if "__main__" == __name__:
    print(obter_diretorio_galeria(1))