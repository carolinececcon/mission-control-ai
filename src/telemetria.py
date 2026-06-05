"""Geração de dados simulados de telemetria — Trilha EnviroSat."""
import random

def coletar():
    """Simula uma leitura de telemetria do satélite ambiental."""
    return {
        "temperatura_sensor": round(random.uniform(15.0, 85.0), 1),
        "energia_disponivel": round(random.uniform(5.0, 100.0), 1),
        "qualidade_optica": round(random.uniform(0.0, 100.0), 1),
        "precisao_geolocalizacao": round(random.uniform(1.0, 50.0), 2),
        "buffer_imagens": round(random.uniform(0.0, 100.0), 1),
    }