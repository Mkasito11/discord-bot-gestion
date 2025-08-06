"""
⚙️ CONFIGURACIÓN DEL SISTEMA DE GESTIÓN
=======================================
Archivo de configuración centralizada para el bot de Discord.
Aquí se definen todas las constantes y configuraciones del sistema.
"""

import os
from typing import Dict, Any

# === CONFIGURACIÓN DEL BOT ===
BOT_NAME = "Sistema de Gestión Empresarial"
BOT_VERSION = "2.3.2"
BOT_DESCRIPTION = "Bot profesional para gestión integral de empresas"

# === CONFIGURACIÓN DE DISCORD ===
APPLICATION_ID = 1392332356618027018
DEFAULT_PREFIX = "/"

# === CONFIGURACIÓN DEL SERVIDOR WEB ===
FLASK_HOST = os.getenv("FLASK_HOST", "0.0.0.0")
FLASK_PORT = int(os.getenv("FLASK_PORT", 8080))
SECRET_KEY = os.getenv("SECRET_KEY", "default-secret-key-change-this")

# === CONFIGURACIÓN DE LOGGING ===
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = "bot.log"

# === CONFIGURACIÓN DE ARCHIVOS ===
DATA_FILES = {
    "tiempos": "tiempos.json",
    "facturas": "facturas.json",
    "lavados": "lavados.json",
    "verificados": "verificados.json",
    "sanciones": "sanciones.json"
}

# === CONFIGURACIÓN DE ROLES ===
ROLES = {
    "JEFES": "JEFES",
    "EN_EXAMEN": "en examen",
    "MODERADOR": "Moderador",
    "USUARIO": "Usuario"
}

# === CONFIGURACIÓN DE CANALES ===
CANALES = {
    "SANCIONES": "🔴sanciones🔴",
    "LOGS": "logs",
    "VERIFICACION": "verificacion",
    "COMANDOS": "comandos"
}

# === CONFIGURACIÓN DE LÍMITES ===
LIMITES = {
    "MAX_MONTO_FACTURA": 999999999,
    "MIN_MONTO_FACTURA": 1,
    "MAX_PORCENTAJE_LAVADO": 100,
    "MIN_PORCENTAJE_LAVADO": 0,
    "MAX_TIEMPO_SESION": 24 * 60,  # 24 horas en minutos
    "MAX_WARNS": 3,
    "MAX_STRIKES": 3
}

# === CONFIGURACIÓN DE MENSAJES ===
MENSAJES = {
    "BIENVENIDA": "🤖 **Sistema de Gestión Empresarial**\nBienvenido al sistema integral de gestión.",
    "ERROR_GENERAL": "❌ Ha ocurrido un error inesperado. Contacta a un administrador.",
    "PERMISO_DENEGADO": "❌ No tienes permisos para usar este comando.",
    "COMANDO_NO_ENCONTRADO": "❌ Comando no encontrado. Usa `/ayuda` para ver los comandos disponibles."
}

# === CONFIGURACIÓN DE EMBEDS ===
COLORES = {
    "EXITO": 0x4ade80,      # Verde
    "ERROR": 0xef4444,      # Rojo
    "ADVERTENCIA": 0xf59e0b, # Amarillo
    "INFO": 0x3b82f6,       # Azul
    "DARK_BLUE": 0x1e3a8a,  # Azul oscuro
    "PURPLE": 0x8b5cf6,     # Púrpura
    "GOLD": 0xfbbf24        # Dorado
}

# === CONFIGURACIÓN DE TIEMPO ===
FORMATOS_FECHA = {
    "CORTO": "%d/%m/%Y",
    "LARGO": "%d/%m/%Y %H:%M:%S",
    "HORA": "%H:%M:%S",
    "ISO": "%Y-%m-%dT%H:%M:%S"
}

# === CONFIGURACIÓN DE BACKUP ===
BACKUP_CONFIG = {
    "ENABLED": os.getenv("ENABLE_BACKUP", "true").lower() == "true",
    "FREQUENCY_HOURS": int(os.getenv("BACKUP_FREQUENCY", 24)),
    "BACKUP_DIR": "backups/",
    "MAX_BACKUPS": 10
}

# === CONFIGURACIÓN DE MONITOREO ===
MONITORING_CONFIG = {
    "ENABLED": os.getenv("ENABLE_MONITORING", "true").lower() == "true",
    "METRICS_FILE": "metrics.json",
    "UPDATE_INTERVAL": 300  # 5 minutos
}

# === FUNCIONES DE CONFIGURACIÓN ===
def get_config() -> Dict[str, Any]:
    """Retorna toda la configuración del sistema"""
    return {
        "bot": {
            "name": BOT_NAME,
            "version": BOT_VERSION,
            "description": BOT_DESCRIPTION,
            "application_id": APPLICATION_ID,
            "prefix": DEFAULT_PREFIX
        },
        "web": {
            "host": FLASK_HOST,
            "port": FLASK_PORT,
            "secret_key": SECRET_KEY
        },
        "logging": {
            "level": LOG_LEVEL,
            "format": LOG_FORMAT,
            "file": LOG_FILE
        },
        "files": DATA_FILES,
        "roles": ROLES,
        "canales": CANALES,
        "limites": LIMITES,
        "mensajes": MENSAJES,
        "colores": COLORES,
        "fechas": FORMATOS_FECHA,
        "backup": BACKUP_CONFIG,
        "monitoring": MONITORING_CONFIG
    }

def validate_config() -> bool:
    """Valida que la configuración sea correcta"""
    try:
        # Validar que el puerto sea un número válido
        if not (1 <= FLASK_PORT <= 65535):
            return False
        
        # Validar que el nivel de logging sea válido
        valid_log_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if LOG_LEVEL not in valid_log_levels:
            return False
        
        # Validar límites
        if LIMITES["MIN_MONTO_FACTURA"] >= LIMITES["MAX_MONTO_FACTURA"]:
            return False
        
        if LIMITES["MIN_PORCENTAJE_LAVADO"] >= LIMITES["MAX_PORCENTAJE_LAVADO"]:
            return False
        
        return True
    except Exception:
        return False

# === INFORMACIÓN DEL SISTEMA ===
SYSTEM_INFO = {
    "python_version": "3.8+",
    "discord_py_version": "2.3.2",
    "flask_version": "3.0.0",
    "supported_platforms": ["Windows", "Linux", "macOS"],
    "min_ram": "512MB",
    "recommended_ram": "1GB"
} 