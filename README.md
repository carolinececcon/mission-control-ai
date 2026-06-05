# 🛰️ Mission Control AI — EnviroSat

> Sistema de monitoramento operacional de satélite ambiental com análise por IA generativa.
> FIAP · Ciência da Computação · Global Solution 2026.1

---

## 👥 Integrantes

| Ana Clara Alcântara | 568463 | 1CCPA |
| Caroline Ceccon | 567964 | 1CCPA |

**Modalidade:** Dupla

---

## 🌳 Trilha escolhida — EnviroSat (Observação Ambiental)

Satélite simulado baseado no modelo Amazônia-1 / Landsat, com sensor térmico e óptico
para detecção de focos de incêndio e monitoramento de desmatamento no Brasil.

---

## 💡 O que o projeto faz

O Mission Control AI é um sistema CLI de monitoramento de missão espacial que:

- Simula em tempo real a telemetria de um satélite ambiental em órbita baixa (LEO)
- Detecta automaticamente anomalias via lógica de thresholds em Python
- Usa IA generativa (Ollama Cloud) para traduzir dados técnicos em linguagem natural
- Conecta cada anomalia técnica ao impacto terrestre — brigadas, IBAMA, INPE

---

## 🎭 Persona atendida

**EVA — Environmental Virtual Analyst**, analista de missão do centro de controle do INPE.
EVA atende três perfis: operadores do centro de controle, coordenadores de brigada de
incêndio e analistas ambientais do IBAMA. Sua função é traduzir dados orbitais em
decisões terrestres claras e objetivas.

---

## 🖥️ Demonstração

![Print 1](assets/screenshot_1.png)
![Print 2](assets/screenshot_2.png)
![Print 3](assets/screenshot_3.png)

---

## 🛠️ Tecnologias utilizadas

- Python 3.10+
- Ollama Cloud API — modelo `gpt-oss:120b`
- `ollama==0.6.2` — cliente Python para Ollama Cloud
- `rich==15.0.0` — interface CLI com painéis coloridos
- `prompt-toolkit==3.0.52` — input editável estilo Claude Code
- `pyfiglet==1.0.4` — banner ASCII art
- `python-dotenv==1.2.2` — gerenciamento seguro de credenciais

---

## ▶️ Como executar

```bash
# 1. Clone o repositório
git clone https://github.com/carolinececcon/mission-control-ai
cd mission-control-ai

# 2. Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Crie o arquivo .env na raiz com sua chave Ollama
echo "OLLAMA_API_KEY=sua_chave_aqui" > .env

# 5. Execute o sistema
python main.py
```

**Comandos disponíveis na CLI:**

| Comando | Função |
|---|---|
| `/status` | Exibe telemetria atual com alertas |
| `/help` | Lista todos os comandos |
| `/clear` | Limpa o terminal |
| `/exit` | Encerra o sistema |
| qualquer pergunta | IA analisa a missão em tempo real |

---

## 🧪 Cenários de teste demonstrados

**1. Operação normal** — todos os parâmetros dentro do range ideal, sem alertas críticos.

**2. Alerta de incêndio crítico** — sensor térmico superaquecido e geolocalização imprecisa,
brigadas em risco de receber coordenadas erradas.

**3. Falha crítica geral** — energia baixa, buffer lotado e qualidade óptica inutilizável,
missão completamente comprometida.

---

## 🧠 System Prompt — iterações

- **v1:** Prompt genérico como "analista espacial" — respostas vagas sem conexão terrestre
- **v2:** Adicionado contexto do EnviroSat e das personas atendidas — respostas mais focadas
- **v3 (atual):** Formato de resposta estruturado em 4 seções + restrição de máximo 4 parágrafos
  — respostas consistentes e objetivas

---

## 💼 Proposta de valor / modelo de negócio

**1. Qual o problema real terrestre que esta missão resolve?**
O Brasil perde milhões de hectares de floresta por ano para incêndios e desmatamento.
A resposta tardia de brigadas é um dos principais fatores de expansão dos focos —
e a tardança começa na demora em interpretar os dados orbitais. O EnviroSat resolve
o gap entre dado bruto do satélite e decisão humana na Terra.

**2. Quem paga pela solução?**
Modelo híbrido — setor público (INPE, IBAMA, órgãos estaduais de meio ambiente)
financia a operação básica via concessão pública, enquanto o setor privado
(seguradoras agrícolas, empresas de compliance ambiental, cooperativas rurais)
paga por acesso premium aos dados de monitoramento via assinatura.

**3. Métrica de impacto**
Se o EnviroSat operar 100% saudável por 1 ano, estima-se o monitoramento contínuo
de aproximadamente 50 milhões de hectares de áreas protegidas, redução de até 30%
no tempo de resposta de brigadas a focos iniciais, e geração de dados para
aproximadamente 2.000 laudos de compliance ambiental por ano.

**4. Modelo de negócio**
Dado-como-serviço (DaaS) com camada de assinatura para acesso à API de alertas
em tempo real, combinado com concessão pública para operação da infraestrutura
orbital. Receita complementar via relatórios de monitoramento sob demanda para
o mercado de crédito de carbono.

---

## ⚠️ Limitações conhecidas

- Os dados de telemetria são gerados aleatoriamente a cada leitura — não há persistência
  entre sessões
- O modelo pode apresentar variação nas respostas por ser não-determinístico
- A simulação não replica com precisão científica os parâmetros reais de um satélite LEO
- Sem conexão com dados reais do INPE ou de satélites em operação

---

## 🎬 Vídeo de demonstração

🔗 [Assistir demonstração no YouTube](https://www.youtube.com/watch?v=SEU_ID_AQUI)

> Configurado como "Não listado" no YouTube.

---

*FIAP · Ciência da Computação · Prompt Engineering and Artificial Intelligence · 2026.1*
