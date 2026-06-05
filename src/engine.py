"""Motor de análise da Mission Control AI."""
import os
from ollama import Client
from dotenv import load_dotenv
from pathlib import Path
from src.telemetria import coletar
from src.alertas import avaliar, tem_critico, resumo

load_dotenv()

TRILHA = "envirosat"

client = Client(
    host="https://ollama.com",
    headers={'Authorization': 'Bearer ' + os.environ.get('OLLAMA_API_KEY', '')}
)

def llm(prompt, system=None, max_tokens=800, temperature=0.3):
    """Envia prompt ao gpt-oss:120b via Ollama Cloud."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    try:
        return client.chat(
            model="gpt-oss:120b", messages=messages,
            options={"num_predict": max_tokens, "temperature": temperature},
            stream=False
        )['message']['content'].strip()
    except Exception as e:
        return f"⚠️ Erro ao consultar IA: {e}"

def load_system_prompt():
    """Lê o system prompt do arquivo prompts/system_prompt.md"""
    path = Path("prompts/system_prompt.md")
    if path.exists():
        return path.read_text(encoding="utf-8")
    return "Você é um assistente."

class MissionEngine:
    def __init__(self):
        self.trilha = TRILHA
        self.system_prompt = load_system_prompt()
        self.historico = []  # memória dos últimos ciclos

    def is_ready(self):
        return True

    def status_snapshot(self):
        """Retorna resumo atual da telemetria."""
        dados = coletar()
        alertas = avaliar(dados)
        linhas = ["📡 STATUS ATUAL DA MISSÃO — EnviroSat\n"]
        linhas.append(f"🌡  Temperatura do sensor : {dados['temperatura_sensor']}°C")
        linhas.append(f"⚡ Energia disponível    : {dados['energia_disponivel']}%")
        linhas.append(f"🔭 Qualidade óptica      : {dados['qualidade_optica']}%")
        linhas.append(f"📍 Precisão geoloc.      : {dados['precisao_geolocalizacao']}m")
        linhas.append(f"💾 Buffer de imagens     : {dados['buffer_imagens']}%")
        linhas.append("")
        for a in alertas:
            emoji = "🔴" if a["nivel"] == "CRITICO" else "🟡" if a["nivel"] == "ATENCAO" else "🟢"
            linhas.append(f"{emoji} {a['mensagem']}")
        return "\n".join(linhas)

    def analyze(self, pergunta_usuario):
        """Analisa a pergunta com base na telemetria + alertas + IA."""
        # 1. Coleta dados
        dados = coletar()
        alertas = avaliar(dados)
        resumo_alertas = resumo(alertas)
        critico = tem_critico(alertas)

        # 2. Guarda no histórico (memória dos últimos 3 ciclos)
        self.historico.append({
            "dados": dados,
            "alertas": resumo_alertas
        })
        if len(self.historico) > 3:
            self.historico.pop(0)

        # 3. Monta contexto do histórico
        historico_texto = ""
        if len(self.historico) > 1:
            historico_texto = "\n\nHISTÓRICO DOS ÚLTIMOS CICLOS:\n"
            for i, ciclo in enumerate(self.historico[:-1]):
                historico_texto += f"Ciclo {i+1}: {ciclo['alertas']}\n"

        # 4. Monta o prompt
        status_critico = "⚠️ SITUAÇÃO CRÍTICA DETECTADA" if critico else "✅ Operação dentro do normal"

        prompt = f"""
{status_critico}

TELEMETRIA ATUAL:
- Temperatura do sensor: {dados['temperatura_sensor']}°C
- Energia disponível: {dados['energia_disponivel']}%
- Qualidade óptica: {dados['qualidade_optica']}%
- Precisão de geolocalização: {dados['precisao_geolocalizacao']}m
- Buffer de imagens: {dados['buffer_imagens']}%

ALERTAS DETECTADOS:
{resumo_alertas}
{historico_texto}
PERGUNTA DO OPERADOR: {pergunta_usuario}
"""

        # 5. Chama a IA e retorna
        return llm(prompt, system=self.system_prompt)