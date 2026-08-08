"""
roteiro.py
Transforma um caso (título + texto bruto) em um roteiro estruturado
pro formato de vídeo do Última Evidência, e estima o tempo de narração.
"""

import os
import re
from datetime import datetime

PASTA_ROTEIROS = "roteiros"

# Velocidade média de narração em português falado com pausas
# dramáticas (típico de vídeo true crime, mais devagar que leitura normal)
PALAVRAS_POR_MINUTO = 130

MODELO_ROTEIRO = """\
=================================================
ROTEIRO — ÚLTIMA EVIDÊNCIA
=================================================
Título do caso: {titulo}
Gerado em: {data_geracao}
Tempo estimado de narração: {tempo_estimado}

-------------------------------------------------
1. GANCHO / ABERTURA (primeiros 10-15s)
-------------------------------------------------
[Escreva aqui uma frase de impacto que prenda o espectador
antes de qualquer explicação. Ex: pergunta intrigante ou o
fato mais chocante do caso, sem spoiler do desfecho.]


-------------------------------------------------
2. INTRODUÇÃO / CONTEXTO
-------------------------------------------------
[Onde e quando aconteceu, quem são as pessoas envolvidas,
contexto social/local relevante.]

{resumo_base}

-------------------------------------------------
3. CRONOLOGIA DOS FATOS
-------------------------------------------------
[Liste os eventos em ordem cronológica. Use marcadores de
tempo quando possível: "No dia X...", "Duas semanas depois...".]

- 
- 
- 

-------------------------------------------------
4. REVIRAVOLTA / PONTO DE TENSÃO
-------------------------------------------------
[O momento em que a investigação muda de rumo, uma prova
nova aparece, ou o(a) suspeito(a) é revelado(a).]


-------------------------------------------------
5. DESFECHO
-------------------------------------------------
[Como o caso terminou: julgamento, sentença, ou se segue
em aberto até hoje.]


-------------------------------------------------
6. ENCERRAMENTO / CTA
-------------------------------------------------
[Reflexão final + call to action: pedir like, comentário
com opinião do espectador, seguir o canal.]


=================================================
FONTE ORIGINAL
=================================================
Link: {link}
"""


def _slugify(texto: str) -> str:
    """Transforma um título em algo seguro pra usar como nome de arquivo."""
    texto = texto.lower().strip()
    texto = re.sub(r"[áàâã]", "a", texto)
    texto = re.sub(r"[éê]", "e", texto)
    texto = re.sub(r"[íî]", "i", texto)
    texto = re.sub(r"[óôõ]", "o", texto)
    texto = re.sub(r"[úû]", "u", texto)
    texto = re.sub(r"[ç]", "c", texto)
    texto = re.sub(r"[^a-z0-9\s-]", "", texto)
    texto = re.sub(r"\s+", "-", texto)
    return texto[:60].strip("-") or "sem-titulo"


def estimar_tempo_narracao(texto: str) -> str:
    """Estima o tempo de narração baseado na contagem de palavras."""
    n_palavras = len(texto.split())
    minutos = n_palavras / PALAVRAS_POR_MINUTO
    total_segundos = int(minutos * 60)
    m, s = divmod(total_segundos, 60)
    return f"~{m}min {s}s (baseado em {n_palavras} palavras de referência)"


def gerar_roteiro(titulo: str, resumo: str = "", link: str = "") -> str:
    """
    Gera o texto do roteiro estruturado e salva em /roteiros como .txt,
    organizado com a data no nome do arquivo. Retorna o caminho salvo.
    """
    os.makedirs(PASTA_ROTEIROS, exist_ok=True)

    data_geracao = datetime.now().strftime("%d/%m/%Y %H:%M")
    tempo_estimado = estimar_tempo_narracao(resumo or titulo)

    conteudo = MODELO_ROTEIRO.format(
        titulo=titulo,
        data_geracao=data_geracao,
        tempo_estimado=tempo_estimado,
        resumo_base=resumo or "[Cole aqui mais detalhes do caso, se tiver.]",
        link=link or "[sem link — caso inserido manualmente]",
    )

    nome_arquivo = f"{datetime.now().strftime('%Y-%m-%d')}_{_slugify(titulo)}.txt"
    caminho = os.path.join(PASTA_ROTEIROS, nome_arquivo)

    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)

    return caminho
