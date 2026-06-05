"""Thresholds e regras de decisão — Trilha EnviroSat."""

def avaliar(dados):
    """
    Avalia os dados de telemetria e retorna lista de alertas.
    Cada alerta tem nivel (OK / ATENCAO / CRITICO) e mensagem.
    """
    alertas = []

    # Temperatura do sensor
    if dados["temperatura_sensor"] > 70:
        alertas.append({
            "parametro": "temperatura_sensor",
            "nivel": "CRITICO",
            "mensagem": f"Temperatura do sensor em {dados['temperatura_sensor']}°C — risco de dano permanente ao payload térmico.",
            "impacto_terrestre": "Detecção de focos de incêndio comprometida. Brigadas podem não receber alertas a tempo."
        })
    elif dados["temperatura_sensor"] > 55:
        alertas.append({
            "parametro": "temperatura_sensor",
            "nivel": "ATENCAO",
            "mensagem": f"Temperatura do sensor em {dados['temperatura_sensor']}°C — monitorar.",
            "impacto_terrestre": "Qualidade das imagens térmicas pode ser reduzida."
        })
    else:
        alertas.append({
            "parametro": "temperatura_sensor",
            "nivel": "OK",
            "mensagem": f"Temperatura do sensor normal: {dados['temperatura_sensor']}°C.",
            "impacto_terrestre": "Nenhum impacto."
        })

    # Energia disponível
    if dados["energia_disponivel"] < 20:
        alertas.append({
            "parametro": "energia_disponivel",
            "nivel": "CRITICO",
            "mensagem": f"Energia em {dados['energia_disponivel']}% — ativando modo economia automaticamente.",
            "impacto_terrestre": "Transmissão de imagens suspensa. Dados de desmatamento não chegam ao IBAMA."
        })
    elif dados["energia_disponivel"] < 40:
        alertas.append({
            "parametro": "energia_disponivel",
            "nivel": "ATENCAO",
            "mensagem": f"Energia em {dados['energia_disponivel']}% — reduzir operações não essenciais.",
            "impacto_terrestre": "Risco de interrupção parcial do monitoramento ambiental."
        })
    else:
        alertas.append({
            "parametro": "energia_disponivel",
            "nivel": "OK",
            "mensagem": f"Energia disponível: {dados['energia_disponivel']}%.",
            "impacto_terrestre": "Nenhum impacto."
        })

    # Qualidade óptica
    if dados["qualidade_optica"] < 40:
        alertas.append({
            "parametro": "qualidade_optica",
            "nivel": "CRITICO",
            "mensagem": f"Qualidade óptica em {dados['qualidade_optica']}% — imagens inutilizáveis.",
            "impacto_terrestre": "Impossível detectar desmatamento ou focos de calor. Áreas protegidas sem monitoramento."
        })
    elif dados["qualidade_optica"] < 70:
        alertas.append({
            "parametro": "qualidade_optica",
            "nivel": "ATENCAO",
            "mensagem": f"Qualidade óptica reduzida: {dados['qualidade_optica']}%.",
            "impacto_terrestre": "Precisão na detecção de focos de incêndio reduzida."
        })
    else:
        alertas.append({
            "parametro": "qualidade_optica",
            "nivel": "OK",
            "mensagem": f"Qualidade óptica normal: {dados['qualidade_optica']}%.",
            "impacto_terrestre": "Nenhum impacto."
        })

    # Precisão de geolocalização
    if dados["precisao_geolocalizacao"] > 30:
        alertas.append({
            "parametro": "precisao_geolocalizacao",
            "nivel": "CRITICO",
            "mensagem": f"Precisão de geolocalização em {dados['precisao_geolocalizacao']}m — inaceitável.",
            "impacto_terrestre": "Coordenadas de focos de incêndio imprecisas. Brigadas podem ser enviadas para local errado."
        })
    elif dados["precisao_geolocalizacao"] > 15:
        alertas.append({
            "parametro": "precisao_geolocalizacao",
            "nivel": "ATENCAO",
            "mensagem": f"Precisão de geolocalização em {dados['precisao_geolocalizacao']}m — monitorar.",
            "impacto_terrestre": "Leve imprecisão nas coordenadas enviadas ao INPE."
        })
    else:
        alertas.append({
            "parametro": "precisao_geolocalizacao",
            "nivel": "OK",
            "mensagem": f"Geolocalização precisa: {dados['precisao_geolocalizacao']}m.",
            "impacto_terrestre": "Nenhum impacto."
        })

    # Buffer de imagens
    if dados["buffer_imagens"] > 90:
        alertas.append({
            "parametro": "buffer_imagens",
            "nivel": "CRITICO",
            "mensagem": f"Buffer de imagens em {dados['buffer_imagens']}% — perigo de perda de dados.",
            "impacto_terrestre": "Imagens de áreas de risco sendo descartadas. Histórico de desmatamento comprometido."
        })
    elif dados["buffer_imagens"] > 70:
        alertas.append({
            "parametro": "buffer_imagens",
            "nivel": "ATENCAO",
            "mensagem": f"Buffer de imagens em {dados['buffer_imagens']}% — priorizar downlink.",
            "impacto_terrestre": "Atraso na entrega de imagens para o INPE e órgãos ambientais."
        })
    else:
        alertas.append({
            "parametro": "buffer_imagens",
            "nivel": "OK",
            "mensagem": f"Buffer de imagens normal: {dados['buffer_imagens']}%.",
            "impacto_terrestre": "Nenhum impacto."
        })

    return alertas


def tem_critico(alertas):
    """Retorna True se houver pelo menos um alerta crítico."""
    return any(a["nivel"] == "CRITICO" for a in alertas)


def resumo(alertas):
    """Retorna um resumo textual dos alertas para injetar no prompt."""
    linhas = []
    for a in alertas:
        linhas.append(f"[{a['nivel']}] {a['parametro']}: {a['mensagem']} | Impacto: {a['impacto_terrestre']}")
    return "\n".join(linhas)