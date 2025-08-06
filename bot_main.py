"""
🤖 BOT DE DISCORD - SISTEMA DE GESTIÓN EMPRESARIAL
==================================================
Bot profesional con comandos slash para gestión integral de:
• Control de tiempos y productividad
• Sistema de facturación y contabilidad
• Gestión financiera y lavado de dinero
• Administración de usuarios y moderación
• Sistema de verificación automatizado

Desarrollado con Discord.py 2.3.2 y Flask 3.0.0
Mantiene el bot activo 24/7 con servidor web integrado
"""

import os
import json
import datetime
import logging
from typing import Optional, Dict, Any
from threading import Thread

import discord
from discord.ext import commands
from discord import app_commands
from flask import Flask, render_template_string

# === CONFIGURACIÓN DE LOGGING ===
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# === CONFIGURACIÓN FLASK ===
app = Flask(__name__)

@app.route('/')
def home():
    """Página principal del servidor web para mantener el bot activo"""
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>🤖 Bot de Discord - Sistema de Gestión</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                padding: 20px;
            }
            
            .container {
                text-align: center;
                background: rgba(255, 255, 255, 0.1);
                padding: 3rem;
                border-radius: 20px;
                backdrop-filter: blur(15px);
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
                border: 1px solid rgba(255, 255, 255, 0.2);
                max-width: 600px;
                width: 100%;
            }
            
            .status {
                color: #4ade80;
                font-size: 1.8rem;
                font-weight: bold;
                margin: 1rem 0;
                text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
            }
            
            .stats {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 1rem;
                margin: 2rem 0;
            }
            
            .stat-item {
                background: rgba(255, 255, 255, 0.1);
                padding: 1rem;
                border-radius: 10px;
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .stat-value {
                font-size: 1.5rem;
                font-weight: bold;
                color: #60a5fa;
            }
            
            .stat-label {
                font-size: 0.9rem;
                opacity: 0.8;
                margin-top: 0.5rem;
            }
            
            .footer {
                margin-top: 2rem;
                opacity: 0.7;
                font-size: 0.9rem;
            }
            
            .pulse {
                animation: pulse 2s infinite;
            }
            
            @keyframes pulse {
                0% { opacity: 1; }
                50% { opacity: 0.7; }
                100% { opacity: 1; }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤖 Sistema de Gestión Discord</h1>
            <p class="status pulse">✅ ESTADO: OPERATIVO</p>
            
            <div class="stats">
                <div class="stat-item">
                    <div class="stat-value">{{ uptime_hours }}h {{ uptime_minutes }}m</div>
                    <div class="stat-label">Tiempo Activo</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">{{ servers }}</div>
                    <div class="stat-label">Servidores</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">{{ users }}</div>
                    <div class="stat-label">Usuarios</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">{{ latency }}ms</div>
                    <div class="stat-label">Latencia</div>
                </div>
            </div>
            
            <div class="footer">
                <p>🕐 Última verificación: {{ timestamp }}</p>
                <p>🔄 Sistema sincronizado y funcionando correctamente</p>
            </div>
        </div>
    </body>
    </html>
    """, 
    uptime_hours=0, 
    uptime_minutes=0, 
    servers=0, 
    users=0, 
    latency=0,
    timestamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

def run_flask():
    """Ejecuta el servidor Flask en segundo plano"""
    try:
        app.run(host='0.0.0.0', port=8080, debug=False)
    except Exception as e:
        logger.error(f"Error al iniciar Flask: {e}")

def keep_alive():
    """Mantiene el bot activo con servidor web"""
    t = Thread(target=run_flask, daemon=True)
    t.start()
    logger.info("🌐 Servidor web iniciado en puerto 8080")

# === CONFIGURACIÓN DISCORD ===
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True

class SistemaGestionBot(commands.Bot):
    """
    Bot principal del Sistema de Gestión Empresarial
    Maneja todos los comandos slash y funcionalidades del sistema
    """
    
    def __init__(self):
        super().__init__(
            command_prefix="/",
            intents=intents,
            case_insensitive=True,
            application_id=1392332356618027018,
            help_command=None  # Deshabilitamos el help por defecto
        )
        self.synced = False
        self.start_time = datetime.datetime.now()
        self.logger = logging.getLogger(__name__)

    async def on_ready(self):
        """Evento ejecutado cuando el bot se conecta exitosamente"""
        if not self.synced:
            try:
                await self.tree.sync()
                self.synced = True
                self.logger.info("✅ Comandos slash sincronizados correctamente")
            except Exception as e:
                self.logger.error(f"❌ Error al sincronizar comandos: {e}")
        
        # Información de conexión
        self.logger.info(f"🤖 Bot conectado como: {self.user}")
        self.logger.info(f"📊 Servidores: {len(self.guilds)}")
        self.logger.info(f"👥 Usuarios totales: {sum(len(guild.members) for guild in self.guilds)}")
        
        # Establecer estado del bot
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="comandos /ayuda"
            )
        )
        
        self.logger.info("🚀 Sistema de Gestión completamente operativo")

    async def on_command_error(self, ctx, error):
        """Manejo centralizado de errores de comandos"""
        if isinstance(error, commands.CommandNotFound):
            embed = discord.Embed(
                title="❌ Comando no encontrado",
                description="Usa `/ayuda` para ver todos los comandos disponibles.",
                color=discord.Color.red()
            )
            embed.set_footer(text="💡 Tip: Todos los comandos usan el formato /comando")
            await ctx.send(embed=embed, delete_after=15)
        else:
            self.logger.error(f"❌ Error en comando: {error}")
            embed = discord.Embed(
                title="⚠️ Error del Sistema",
                description="Ha ocurrido un error inesperado. Contacta a un administrador.",
                color=discord.Color.orange()
            )
            await ctx.send(embed=embed, delete_after=10)

# === INICIALIZACIÓN DEL BOT ===
bot = SistemaGestionBot()

# === FUNCIONES UTILITARIAS ===
def formatear_monto(monto: int) -> str:
    """Formatea un monto con separadores de miles y símbolo de moneda"""
    return f"${monto:,}".replace(",", ".")

def cargar_json(archivo: str, default: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Carga datos desde un archivo JSON de forma segura
    
    Args:
        archivo: Ruta del archivo JSON
        default: Valor por defecto si el archivo no existe
    
    Returns:
        Diccionario con los datos cargados
    """
    if default is None:
        default = {}
    
    try:
        if not os.path.exists(archivo):
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(default, f, indent=4, ensure_ascii=False)
            return default
        
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError, PermissionError) as e:
        logger.error(f"Error al cargar {archivo}: {e}")
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(default, f, indent=4, ensure_ascii=False)
        return default

def guardar_json(archivo: str, datos: Dict[str, Any]) -> bool:
    """
    Guarda datos en un archivo JSON de forma segura
    
    Args:
        archivo: Ruta del archivo JSON
        datos: Datos a guardar
    
    Returns:
        True si se guardó exitosamente, False en caso contrario
    """
    try:
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
        return True
    except (PermissionError, OSError) as e:
        logger.error(f"Error al guardar {archivo}: {e}")
        return False

def verificar_rol(interaction: discord.Interaction, rol_nombre: str) -> bool:
    """
    Verifica si el usuario tiene un rol específico
    
    Args:
        interaction: Interacción de Discord
        rol_nombre: Nombre del rol a verificar
    
    Returns:
        True si el usuario tiene el rol, False en caso contrario
    """
    if not interaction.guild:
        return False
    
    rol = discord.utils.get(interaction.guild.roles, name=rol_nombre)
    return rol in interaction.user.roles if rol else False

def crear_embed_error(titulo: str, descripcion: str) -> discord.Embed:
    """Crea un embed de error estandarizado"""
    embed = discord.Embed(
        title=f"❌ {titulo}",
        description=descripcion,
        color=discord.Color.red()
    )
    embed.set_footer(text="💡 Si el problema persiste, contacta a un administrador")
    return embed

def crear_embed_exito(titulo: str, descripcion: str) -> discord.Embed:
    """Crea un embed de éxito estandarizado"""
    embed = discord.Embed(
        title=f"✅ {titulo}",
        description=descripcion,
        color=discord.Color.green()
    )
    return embed

# === COMANDOS BÁSICOS ===
@bot.tree.command(name="ping", description="🏓 Verifica la latencia y estado del sistema")
async def ping(interaction: discord.Interaction):
    """Comando para verificar la latencia y estado del bot"""
    latencia = round(bot.latency * 1000)
    uptime = datetime.datetime.now() - bot.start_time
    horas = int(uptime.total_seconds() // 3600)
    minutos = int((uptime.total_seconds() % 3600) // 60)
    
    embed = discord.Embed(
        title="🏓 **ESTADO DEL SISTEMA**",
        description="```md\n# VERIFICACIÓN DE CONECTIVIDAD\n```\nInformación detallada sobre el estado del bot:",
        color=discord.Color.green()
    )
    
    embed.add_field(
        name="📡 **CONECTIVIDAD**",
        value=f"```\n🟢 Latencia: {latencia}ms\n🟢 Estado: CONECTADO\n🟢 Sincronización: {'✅ COMPLETA' if bot.synced else '⏳ EN PROCESO'}\n```",
        inline=False
    )
    
    embed.add_field(
        name="⏱️ **TIEMPO DE ACTIVIDAD**",
        value=f"```\n🕐 Tiempo activo: {horas}h {minutos}m\n📅 Iniciado: {bot.start_time.strftime('%d/%m/%Y %H:%M')}\n🔄 Última verificación: {datetime.datetime.now().strftime('%H:%M:%S')}\n```",
        inline=False
    )
    
    embed.add_field(
        name="📊 **ESTADÍSTICAS**",
        value=f"```\n🏢 Servidores: {len(bot.guilds)}\n👥 Usuarios: {sum(len(guild.members) for guild in bot.guilds):,}\n🌐 Servidor web: ACTIVO\n```",
        inline=False
    )
    
    embed.set_footer(
        text=f"🏓 Verificación solicitada por {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=bot.user.avatar.url if bot.user.avatar else None)
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="ayuda", description="📚 Muestra todos los comandos disponibles del sistema")
async def ayuda(interaction: discord.Interaction):
    """Comando de ayuda que muestra todos los comandos disponibles"""
    embed = discord.Embed(
        title="🤖 **SISTEMA DE GESTIÓN EMPRESARIAL**",
        description=(
            "```md\n# MANUAL DE USUARIO COMPLETO\n```\n"
            "Bienvenido al sistema de gestión integral. Aquí encontrarás todos los comandos "
            "organizados por categorías para una navegación eficiente:"
        ),
        color=discord.Color.dark_blue()
    )
    
    # Comandos de tiempo
    embed.add_field(
        name="⏰ **SISTEMA DE CONTROL DE TIEMPOS**",
        value=(
            "```md\n"
            "📝 /entrada        → Registrar entrada de trabajo\n"
            "📝 /salida         → Registrar salida de trabajo\n"
            "📊 /horas          → Ver tiempo total trabajado\n"
            "👥 /bitacoras      → Ver usuarios con entrada activa\n"
            "```"
        ),
        inline=False
    )
    
    # Comandos de facturación
    embed.add_field(
        name="🧾 **SISTEMA DE FACTURACIÓN**",
        value=(
            "```md\n"
            "💰 /factura        → Registrar nueva factura\n"
            "✏️ /editfactura    → Editar última factura\n"
            "📊 /facturas       → Ver resumen personal\n"
            "```"
        ),
        inline=False
    )
    
    # Comandos de lavado
    embed.add_field(
        name="💱 **SISTEMA DE GESTIÓN FINANCIERA**",
        value=(
            "```md\n"
            "🏦 /lavardinero    → Lavar dinero (JEFES)\n"
            "✏️ /editlavado     → Editar lavado (JEFES)\n"
            "📊 /lavadostotales → Ver estadísticas (JEFES)\n"
            "```"
        ),
        inline=False
    )
    
    # Comandos de administración
    embed.add_field(
        name="⚙️ **COMANDOS ADMINISTRATIVOS**",
        value=(
            "```md\n"
            "⏰ /addtime        → Agregar tiempo (JEFES)\n"
            "⏰ /cleartime      → Restar tiempo (JEFES)\n"
            "🔄 /resetalltimes  → Resetear todos los tiempos\n"
            "🧾 /clearfactura   → Restar facturación (JEFES)\n"
            "🧹 /clearallfacturas → Borrar todas las facturas\n"
            "💥 /resetlavados   → Resetear lavados (JEFES)\n"
            "📊 /allfacturas    → Ver total general (JEFES)\n"
            "📈 /viewall        → Vista completa (JEFES)\n"
            "🚨 /cerrarbitacora → Cerrar bitácora y sancionar\n"
            "🔄 /resetall       → Reiniciar todo el sistema\n"
            "```"
        ),
        inline=False
    )
    
    # Comandos de moderación
    embed.add_field(
        name="🛡️ **SISTEMA DE MODERACIÓN**",
        value=(
            "```md\n"
            "❌ /strike @usuario motivo     → Aplicar strike\n"
            "⚠️ /warn @usuario motivo       → Aplicar warning\n"
            "🟢 /clearwarn @usuario cant motivo → Remover warnings\n"
            "🟢 /clearstrikes @usuario cant motivo → Remover strikes\n"
            "```"
        ),
        inline=False
    )
    
    # Comandos adicionales
    embed.add_field(
        name="🛠️ **HERRAMIENTAS ADICIONALES**",
        value=(
            "```md\n"
            "🖼️ /embedimage        → Crear embed con imagen\n"
            "✅ /enviarverificacion → Enviar verificación\n"
            "🏓 /ping              → Verificar estado del sistema\n"
            "ℹ️ /info              → Información del bot\n"
            "```"
        ),
        inline=False
    )
    
    embed.add_field(
        name="💡 **INFORMACIÓN IMPORTANTE**",
        value=(
            "```md\n"
            "> Los comandos marcados con (JEFES) requieren el rol correspondiente\n"
            "> Todos los comandos usan el formato /comando\n"
            "> Los datos se guardan automáticamente en tiempo real\n"
            "> Para soporte técnico, contacta a un administrador\n"
            "```"
        ),
        inline=False
    )
    
    embed.set_footer(
        text="🤖 Sistema desarrollado para máxima eficiencia y profesionalismo",
        icon_url=bot.user.avatar.url if bot.user.avatar else None
    )
    embed.set_thumbnail(url=bot.user.avatar.url if bot.user.avatar else None)
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="info", description="ℹ️ Información detallada del sistema")
async def info(interaction: discord.Interaction):
    """Comando que muestra información detallada del sistema"""
    uptime = datetime.datetime.now() - bot.start_time
    horas = int(uptime.total_seconds() // 3600)
    minutos = int((uptime.total_seconds() % 3600) // 60)
    
    embed = discord.Embed(
        title="🤖 **INFORMACIÓN DEL SISTEMA DE GESTIÓN**",
        description=(
            "```md\n# ESPECIFICACIONES TÉCNICAS\n```\n"
            "Información detallada sobre el sistema de gestión empresarial:"
        ),
        color=discord.Color.dark_blue()
    )
    
    # Información básica
    embed.add_field(
        name="📋 **INFORMACIÓN BÁSICA**",
        value=(
            f"```\n"
            f"🤖 Nombre: {bot.user.name}\n"
            f"🆔 ID: {bot.user.id}\n"
            f"📅 Creado: {bot.user.created_at.strftime('%d/%m/%Y')}\n"
            f"🔧 Versión: 2.3.2\n"
            f"```"
        ),
        inline=False
    )
    
    # Estadísticas del sistema
    embed.add_field(
        name="📊 **ESTADÍSTICAS DEL SISTEMA**",
        value=(
            f"```\n"
            f"🏢 Servidores: {len(bot.guilds)}\n"
            f"👥 Usuarios totales: {sum(len(guild.members) for guild in bot.guilds):,}\n"
            f"⏱️ Tiempo activo: {horas}h {minutos}m\n"
            f"📡 Latencia: {round(bot.latency * 1000)}ms\n"
            f"🔄 Comandos sincronizados: {len(bot.tree.get_commands())}\n"
            f"```"
        ),
        inline=False
    )
    
    # Estado del sistema
    embed.add_field(
        name="🟢 **ESTADO DEL SISTEMA**",
        value=(
            "```md\n"
            "✅ Bot: CONECTADO Y OPERATIVO\n"
            "✅ Comandos: SINCRONIZADOS\n"
            "✅ Base de datos: OPERATIVA\n"
            "✅ Servidor web: ACTIVO\n"
            "✅ Sistema de logs: FUNCIONANDO\n"
            "```"
        ),
        inline=False
    )
    
    # Características del sistema
    embed.add_field(
        name="🚀 **CARACTERÍSTICAS DEL SISTEMA**",
        value=(
            "```md\n"
            "• Control de tiempos y productividad\n"
            "• Sistema de facturación avanzado\n"
            "• Gestión financiera y lavado\n"
            "• Moderación y administración\n"
            "• Verificación automatizada\n"
            "• Logs detallados y auditoría\n"
            "```"
        ),
        inline=False
    )
    
    embed.set_thumbnail(url=bot.user.avatar.url if bot.user.avatar else None)
    embed.set_footer(
        text=f"🤖 Información solicitada por {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    
    await interaction.response.send_message(embed=embed)

# === COMANDOS DE CONTROL DE TIEMPOS ===
@bot.tree.command(name="entrada", description="⏰ Registrar entrada de trabajo")
async def entrada(interaction: discord.Interaction):
    """Registra la entrada de trabajo del usuario"""
    datos = cargar_json("tiempos.json")
    user_id = str(interaction.user.id)

    if user_id in datos and datos[user_id].get("entrada"):
        embed = crear_embed_error(
            "Entrada Ya Registrada",
            "Ya tienes una entrada activa registrada. Debes cerrar tu sesión actual antes de registrar una nueva entrada."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    ahora = datetime.datetime.now()
    datos.setdefault(user_id, {})
    datos[user_id]["entrada"] = ahora.isoformat()
    
    if guardar_json("tiempos.json", datos):
        embed = discord.Embed(
            title="✅ **ENTRADA REGISTRADA**",
            description=(
                "```md\n# SESIÓN INICIADA\n```\n"
                f"🟢 **Entrada registrada exitosamente**\n\n"
                f"⏰ **Hora de entrada:** `{ahora.strftime('%H:%M:%S')}`\n"
                f"📅 **Fecha:** `{ahora.strftime('%d/%m/%Y')}`\n"
                f"👤 **Usuario:** {interaction.user.mention}\n\n"
                f"💡 **Recuerda:** Cierra tu sesión con `/salida` al terminar"
            ),
            color=discord.Color.green()
        )
        embed.set_footer(
            text=f"⏰ Entrada registrada por {interaction.user.display_name}",
            icon_url=interaction.user.avatar.url if interaction.user.avatar else None
        )
        embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
        await interaction.response.send_message(embed=embed)
    else:
        embed = crear_embed_error(
            "Error del Sistema",
            "No se pudo registrar la entrada. Intenta nuevamente o contacta a un administrador."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)

@bot.tree.command(name="salida", description="⏰ Registrar salida de trabajo")
async def salida(interaction: discord.Interaction):
    """Registra la salida de trabajo del usuario"""
    datos = cargar_json("tiempos.json")
    user_id = str(interaction.user.id)

    if user_id not in datos or not datos[user_id].get("entrada"):
        embed = crear_embed_error(
            "No Hay Entrada Activa",
            "No tienes una entrada registrada para cerrar. Registra una entrada primero con `/entrada`."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    entrada_time = datetime.datetime.fromisoformat(datos[user_id]["entrada"])
    ahora = datetime.datetime.now()
    tiempo_trabajado = ahora - entrada_time
    minutos = int(tiempo_trabajado.total_seconds() // 60)

    # Actualizar datos
    datos[user_id]["minutos"] = datos[user_id].get("minutos", 0) + minutos
    datos[user_id]["entrada"] = None
    
    if guardar_json("tiempos.json", datos):
        horas = minutos // 60
        min_restantes = minutos % 60

        embed = discord.Embed(
            title="🔴 **SALIDA REGISTRADA**",
            description=(
                "```md\n# SESIÓN FINALIZADA\n```\n"
                f"✅ **Salida registrada exitosamente**\n\n"
                f"⏰ **Hora de salida:** `{ahora.strftime('%H:%M:%S')}`\n"
                f"⏱️ **Tiempo trabajado:** `{horas}h {min_restantes}m`\n"
                f"📅 **Fecha:** `{ahora.strftime('%d/%m/%Y')}`\n"
                f"👤 **Usuario:** {interaction.user.mention}\n\n"
                f"📊 **Total acumulado:** `{datos[user_id]['minutos'] // 60}h {datos[user_id]['minutos'] % 60}m`"
            ),
            color=discord.Color.orange()
        )
        embed.set_footer(
            text=f"⏰ Salida registrada por {interaction.user.display_name}",
            icon_url=interaction.user.avatar.url if interaction.user.avatar else None
        )
        embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
        await interaction.response.send_message(embed=embed)
    else:
        embed = crear_embed_error(
            "Error del Sistema",
            "No se pudo registrar la salida. Intenta nuevamente o contacta a un administrador."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)

@bot.tree.command(name="horas", description="⏱️ Ver tiempo total trabajado")
async def horas(interaction: discord.Interaction):
    """Muestra el tiempo total trabajado por el usuario"""
    datos = cargar_json("tiempos.json")
    user_id = str(interaction.user.id)
    total_minutos = datos.get(user_id, {}).get("minutos", 0)
    entrada_activa = datos.get(user_id, {}).get("entrada")

    horas = total_minutos // 60
    minutos = total_minutos % 60

    embed = discord.Embed(
        title="⏱️ **RESUMEN DE TIEMPO TRABAJADO**",
        description=(
            "```md\n# ESTADÍSTICAS DE PRODUCTIVIDAD\n```\n"
            f"📊 **Información detallada de tu tiempo de trabajo:**"
        ),
        color=discord.Color.blue()
    )
    
    embed.add_field(
        name="📈 **TIEMPO ACUMULADO**",
        value=f"```\n⏱️ Total: {horas}h {minutos}m\n📊 Minutos: {total_minutos:,}\n📅 Última actualización: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n```",
        inline=False
    )
    
    if entrada_activa:
        entrada_time = datetime.datetime.fromisoformat(entrada_activa)
        ahora = datetime.datetime.now()
        tiempo_actual = ahora - entrada_time
        min_actuales = int(tiempo_actual.total_seconds() // 60)
        horas_actuales = min_actuales // 60
        min_restantes = min_actuales % 60
        
        embed.add_field(
            name="🟢 **SESIÓN ACTUAL**",
            value=f"```\n⏰ Entrada: {entrada_time.strftime('%H:%M:%S')}\n⏱️ Tiempo actual: {horas_actuales}h {min_restantes}m\n🔄 Estado: ACTIVA\n```",
            inline=False
        )
    else:
        embed.add_field(
            name="🔴 **SESIÓN ACTUAL**",
            value="```\n⏰ Entrada: No registrada\n⏱️ Tiempo actual: 0h 0m\n🔄 Estado: INACTIVA\n```",
            inline=False
        )
    
    # Mensaje motivacional
    if total_minutos > 0:
        if total_minutos >= 480:  # 8 horas
            mensaje = "🌟 ¡Excelente trabajo! Has superado las 8 horas de productividad."
        elif total_minutos >= 240:  # 4 horas
            mensaje = "💪 ¡Muy buen trabajo! Mantén ese ritmo de productividad."
        else:
            mensaje = "🚀 ¡Sigue así! Cada minuto cuenta para tu crecimiento profesional."
    else:
        mensaje = "🎯 ¡Comienza tu jornada de trabajo registrando tu entrada!"
    
    embed.add_field(
        name="💡 **MENSAJE MOTIVACIONAL**",
        value=f"```\n{mensaje}\n```",
        inline=False
    )
    
    embed.set_footer(
        text=f"⏱️ Resumen solicitado por {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="bitacoras", description="📋 Ver usuarios con entrada activa")
async def bitacoras(interaction: discord.Interaction):
    """Muestra todos los usuarios que tienen una entrada activa"""
    datos = cargar_json("tiempos.json")
    ahora = datetime.datetime.now()
    usuarios_activos = []

    for user_id, info in datos.items():
        entrada = info.get("entrada")
        if entrada:
            try:
                entrada_dt = datetime.datetime.fromisoformat(entrada)
                tiempo_trabajado = ahora - entrada_dt
                minutos = int(tiempo_trabajado.total_seconds() // 60)
                horas = minutos // 60
                min_restantes = minutos % 60
                usuario = await bot.fetch_user(int(user_id))
                usuarios_activos.append({
                    "usuario": usuario,
                    "entrada": entrada_dt,
                    "tiempo": f"{horas}h {min_restantes}m" if horas > 0 else f"{minutos}m",
                    "minutos": minutos
                })
            except (ValueError, discord.NotFound):
                continue

    if not usuarios_activos:
        embed = discord.Embed(
            title="📋 **BITÁCORA DE ENTRADAS**",
            description=(
                "```md\n# ESTADO ACTUAL DEL EQUIPO\n```\n"
                "🟢 **No hay usuarios con entrada activa en este momento.**\n\n"
                "💡 **Información:** Todos los miembros del equipo han cerrado sus sesiones."
            ),
            color=discord.Color.green()
        )
    else:
        # Ordenar por tiempo de trabajo (más tiempo primero)
        usuarios_activos.sort(key=lambda x: x["minutos"], reverse=True)
        
        lista_usuarios = []
        for i, usuario in enumerate(usuarios_activos, 1):
            tiempo_formato = usuario["entrada"].strftime("%H:%M:%S")
            lista_usuarios.append(
                f"**{i}.** 👤 {usuario['usuario'].mention}\n"
                f"    ⏰ **Entrada:** `{tiempo_formato}`\n"
                f"    ⏱️ **Tiempo:** `{usuario['tiempo']}`"
            )
        
        embed = discord.Embed(
            title="📋 **BITÁCORA DE ENTRADAS ACTIVAS**",
            description=(
                f"```md\n# USUARIOS ACTIVOS: {len(usuarios_activos)}\n```\n"
                f"📊 **Estado actual del equipo de trabajo:**\n\n" + "\n\n".join(lista_usuarios)
            ),
            color=discord.Color.blue()
        )
        
        # Calcular estadísticas
        tiempo_promedio = sum(usuario["minutos"] for usuario in usuarios_activos) / len(usuarios_activos)
        tiempo_total = sum(usuario["minutos"] for usuario in usuarios_activos)
        
        embed.add_field(
            name="📈 **ESTADÍSTICAS DEL EQUIPO**",
            value=(
                f"```\n"
                f"👥 Usuarios activos: {len(usuarios_activos)}\n"
                f"⏱️ Tiempo promedio: {int(tiempo_promedio)}m\n"
                f"⏱️ Tiempo total: {tiempo_total // 60}h {tiempo_total % 60}m\n"
                f"🕐 Última actualización: {ahora.strftime('%H:%M:%S')}\n"
                f"```"
            ),
            inline=False
        )
        
        # Análisis de productividad
        if tiempo_promedio >= 60:  # Más de 1 hora promedio
            analisis = "🌟 **Excelente productividad del equipo**"
        elif tiempo_promedio >= 30:  # Más de 30 minutos promedio
            analisis = "💪 **Buena productividad del equipo**"
        else:
            analisis = "🚀 **Equipo comenzando sus actividades**"
        
        embed.add_field(
            name="💡 **ANÁLISIS DE PRODUCTIVIDAD**",
            value=f"```\n{analisis}\n```",
            inline=False
        )

    embed.set_footer(
        text=f"📋 Bitácora solicitada por {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
    
    await interaction.response.send_message(embed=embed)

# === COMANDOS DE SISTEMA DE FACTURACIÓN ===
@bot.tree.command(name="factura", description="🧾 Registrar una nueva factura")
@app_commands.describe(monto="Monto a facturar (debe ser mayor a 0)")
async def factura(interaction: discord.Interaction, monto: int):
    """Registra una nueva factura en el sistema"""
    if monto <= 0:
        embed = crear_embed_error(
            "Monto Inválido",
            "El monto debe ser mayor a 0. Por favor, ingresa un valor válido."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos = cargar_json("facturas.json")
    user_id = str(interaction.user.id)

    datos.setdefault(user_id, {"total": 0, "cantidad": 0, "ultima": 0, "facturas": []})
    datos[user_id]["total"] += monto
    datos[user_id]["cantidad"] += 1
    datos[user_id]["ultima"] = monto
    
    # Agregar factura al historial
    datos[user_id]["facturas"].append({
        "monto": monto,
        "fecha": datetime.datetime.now().isoformat(),
        "numero": datos[user_id]["cantidad"]
    })

    if guardar_json("facturas.json", datos):
        embed = discord.Embed(
            title="✅ **FACTURA REGISTRADA**",
            description=(
                "```md\n# FACTURA CREADA EXITOSAMENTE\n```\n"
                f"🧾 **Factura registrada correctamente**\n\n"
                f"💰 **Monto:** `{formatear_monto(monto)}`\n"
                f"📅 **Fecha:** `{datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}`\n"
                f"👤 **Usuario:** {interaction.user.mention}\n"
                f"📊 **Número de factura:** `#{datos[user_id]['cantidad']}`\n\n"
                f"📈 **Total acumulado:** `{formatear_monto(datos[user_id]['total'])}`"
            ),
            color=discord.Color.green()
        )
        embed.set_footer(
            text=f"🧾 Factura registrada por {interaction.user.display_name}",
            icon_url=interaction.user.avatar.url if interaction.user.avatar else None
        )
        embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
        await interaction.response.send_message(embed=embed)
    else:
        embed = crear_embed_error(
            "Error del Sistema",
            "No se pudo registrar la factura. Intenta nuevamente o contacta a un administrador."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)

@bot.tree.command(name="editfactura", description="✏️ Editar la última factura registrada")
@app_commands.describe(nuevo_monto="Nuevo monto de la factura")
async def editfactura(interaction: discord.Interaction, nuevo_monto: int):
    """Edita la última factura registrada por el usuario"""
    if nuevo_monto <= 0:
        embed = crear_embed_error(
            "Monto Inválido",
            "El monto debe ser mayor a 0. Por favor, ingresa un valor válido."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos = cargar_json("facturas.json")
    user_id = str(interaction.user.id)

    if user_id not in datos or datos[user_id]["cantidad"] == 0:
        embed = crear_embed_error(
            "No Hay Facturas",
            "No tienes facturas previas que editar. Registra una factura primero con `/factura`."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    anterior = datos[user_id]["ultima"]
    diferencia = nuevo_monto - anterior
    datos[user_id]["total"] += diferencia
    datos[user_id]["ultima"] = nuevo_monto

    if guardar_json("facturas.json", datos):
        embed = discord.Embed(
            title="✏️ **FACTURA EDITADA**",
            description=(
                "```md\n# FACTURA ACTUALIZADA\n```\n"
                f"✅ **Factura editada exitosamente**\n\n"
                f"💰 **Monto anterior:** `{formatear_monto(anterior)}`\n"
                f"💰 **Monto nuevo:** `{formatear_monto(nuevo_monto)}`\n"
                f"📊 **Diferencia:** `{formatear_monto(diferencia)}`\n"
                f"👤 **Usuario:** {interaction.user.mention}\n"
                f"📅 **Fecha de edición:** `{datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}`\n\n"
                f"📈 **Total actualizado:** `{formatear_monto(datos[user_id]['total'])}`"
            ),
            color=discord.Color.orange()
        )
        embed.set_footer(
            text=f"✏️ Factura editada por {interaction.user.display_name}",
            icon_url=interaction.user.avatar.url if interaction.user.avatar else None
        )
        embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
        await interaction.response.send_message(embed=embed)
    else:
        embed = crear_embed_error(
            "Error del Sistema",
            "No se pudo editar la factura. Intenta nuevamente o contacta a un administrador."
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)

@bot.tree.command(name="facturas", description="📊 Ver resumen completo de facturas")
async def facturas(interaction: discord.Interaction):
    """Muestra un resumen completo de las facturas del usuario"""
    datos = cargar_json("facturas.json")
    user_id = str(interaction.user.id)
    user_data = datos.get(user_id, {})
    total = user_data.get("total", 0)
    cantidad = user_data.get("cantidad", 0)
    ultima = user_data.get("ultima", 0)

    embed = discord.Embed(
        title="📊 **RESUMEN DE FACTURACIÓN**",
        description=(
            "```md\n# ESTADÍSTICAS DE FACTURACIÓN\n```\n"
            f"📊 **Información detallada de tu facturación:**"
        ),
        color=discord.Color.blue()
    )
    
    embed.add_field(
        name="💰 **RESUMEN FINANCIERO**",
        value=f"```\n💰 Total facturado: {formatear_monto(total)}\n🧾 Cantidad de facturas: {cantidad}\n💵 Última factura: {formatear_monto(ultima)}\n```",
        inline=False
    )
    
    if cantidad > 0:
        promedio = total / cantidad
        embed.add_field(
            name="📈 **ESTADÍSTICAS ADICIONALES**",
            value=f"```\n📊 Promedio por factura: {formatear_monto(int(promedio))}\n📅 Última actualización: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n```",
            inline=False
        )
        
        # Análisis de rendimiento
        if total >= 1000000:  # Más de 1M
            analisis = "🌟 **Excelente rendimiento financiero**"
        elif total >= 100000:  # Más de 100K
            analisis = "💪 **Muy buen rendimiento financiero**"
        elif total >= 10000:  # Más de 10K
            analisis = "🚀 **Buen rendimiento financiero**"
        else:
            analisis = "🎯 **Comienza tu facturación para ver resultados**"
        
        embed.add_field(
            name="💡 **ANÁLISIS DE RENDIMIENTO**",
            value=f"```\n{analisis}\n```",
            inline=False
        )
    else:
        embed.add_field(
            name="💡 **INFORMACIÓN**",
            value="```\n🎯 No tienes facturas registradas aún.\n💡 Usa /factura para comenzar a facturar.\n```",
            inline=False
        )
    
    embed.set_footer(
        text=f"📊 Resumen solicitado por {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
    
    await interaction.response.send_message(embed=embed)

# === COMANDOS DE LAVADO ===
@bot.tree.command(name="lavardinero", description="💰 Lavar dinero (solo JEFES)")
@app_commands.describe(
    monto="Monto de dinero a lavar",
    porcentaje="Porcentaje que te quedás (0-100)"
)
async def lavardinero(interaction: discord.Interaction, monto: int, porcentaje: int):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    if monto <= 0 or not (0 <= porcentaje <= 100):
        embed = discord.Embed(
            title="❌ Datos inválidos",
            description="El monto debe ser mayor a 0 y el porcentaje entre 0 y 100.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    data = cargar_json("lavados.json", {"facturas": [], "contador": 0})
    numero = data.get("contador", 0) + 1
    tu_ganancia = int(monto * porcentaje / 100)
    ganancia_cliente = monto - tu_ganancia

    data["facturas"].append({
        "numero": numero,
        "autor_id": str(interaction.user.id),
        "monto": monto,
        "porcentaje": porcentaje
    })
    data["contador"] = numero
    guardar_json("lavados.json", data)

    embed = discord.Embed(
        title="💰 Lavado de Dinero Completado",
        description=(
            f"📄 **Factura de lavado:** #{numero}\n\n"
            f"💰 **Dinero a lavar:** {formatear_monto(monto)}\n"
            f"🔣 **Tu porcentaje:** {porcentaje}%\n\n"
            "💵 **¡Dinero convertido exitosamente!**\n\n"
            f"💵 **Tu ganancia:** {formatear_monto(tu_ganancia)}\n"
            f"💵 **Ganancia del cliente:** {formatear_monto(ganancia_cliente)}"
        ),
        color=discord.Color.gold()
    )
    embed.set_footer(text=f"Lavado realizado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="lavadostotales", description="📊 Ver estadísticas de lavados (solo JEFES)")
async def lavadostotales(interaction: discord.Interaction):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    data = cargar_json("lavados.json", {"facturas": [], "contador": 0})
    facturas = data.get("facturas", [])

    if not facturas:
        embed = discord.Embed(
            title="📊 Estadísticas de Lavados",
            description="❌ No hay facturas de lavado registradas.",
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=embed)
        return

    total_facturas = len(facturas)
    usuarios_unicos = set(f["autor_id"] for f in facturas)
    total_monto = sum(f["monto"] for f in facturas)
    lavados_por_usuario = {}

    for factura in facturas:
        user_id = factura["autor_id"]
        monto = factura["monto"]
        lavados_por_usuario[user_id] = lavados_por_usuario.get(user_id, 0) + monto

    jefes_lista = []
    lavados_detalle = []

    for user_id in usuarios_unicos:
        miembro = interaction.guild.get_member(int(user_id))
        if miembro:
            jefes_lista.append(f"👤 {miembro.mention}")
            lavados_detalle.append(f"👤 {miembro.mention} **{formatear_monto(lavados_por_usuario[user_id])}**")
        else:
            jefes_lista.append(f"👤 (usuario eliminado)")
            lavados_detalle.append(f"👤 (usuario eliminado) **{formatear_monto(lavados_por_usuario[user_id])}**")

    embed = discord.Embed(
        title="💱 **ESTADÍSTICAS DE LAVADO**",
        description=(
            f"```md\n# RESUMEN GENERAL\n```\n"
            f"📊 **Información detallada del sistema de lavado:**\n\n"
            f"📄 **Total de facturas:** `{total_facturas}`\n"
            f"👥 **Usuarios únicos:** `{len(usuarios_unicos)}`\n"
            f"💰 **Dinero total lavado:** `{formatear_monto(total_monto)}`"
        ),
        color=discord.Color.dark_blue()
    )
    
    # Jefes que utilizaron el sistema
    embed.add_field(
        name="👑 **JEFES ACTIVOS**",
        value="\n".join(jefes_lista) if jefes_lista else "```\nNingún jefe ha utilizado el sistema aún.\n```",
        inline=False
    )
    
    # Dinero lavado por jefe
    embed.add_field(
        name="💰 **DINERO LAVADO POR JEFE**",
        value="\n".join(lavados_detalle) if lavados_detalle else "```\nNo hay datos de lavado registrados.\n```",
        inline=False
    )
    
    # Estadísticas adicionales
    if total_facturas > 0:
        promedio_por_factura = total_monto / total_facturas
        embed.add_field(
            name="📈 **ESTADÍSTICAS ADICIONALES**",
            value=(
                f"```\n"
                f"📊 Promedio por factura: {formatear_monto(int(promedio_por_factura))}\n"
                f"👥 Promedio por jefe: {formatear_monto(int(total_monto / len(usuarios_unicos)))}\n"
                f"📅 Última actualización: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
                f"```"
            ),
            inline=False
        )
    
    embed.add_field(
        name="🎉 **CONCLUSIÓN**",
        value="```md\n> ¡Excelente trabajo esta semana!\n> El sistema de lavado está funcionando perfectamente.\n```",
        inline=False
    )
    
    embed.set_footer(text=f"💱 Estadísticas solicitadas por {interaction.user.display_name}", icon_url=interaction.user.avatar.url if interaction.user.avatar else None)
    embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
    await interaction.response.send_message(embed=embed)

# === COMANDOS DE ADMINISTRACIÓN ===
@bot.tree.command(name="addtime", description="⏰ Agregar minutos a un usuario (solo JEFES)")
@app_commands.describe(
    miembro="Usuario al que se le agregan minutos",
    minutos="Cantidad de minutos a agregar"
)
async def addtime(interaction: discord.Interaction, miembro: discord.Member, minutos: int):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    if minutos <= 0:
        embed = discord.Embed(
            title="❌ Error de entrada",
            description="Los minutos deben ser mayores a 0.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos = cargar_json("tiempos.json")
    user_id = str(miembro.id)

    datos.setdefault(user_id, {})
    datos[user_id]["minutos"] = datos[user_id].get("minutos", 0) + minutos
    guardar_json("tiempos.json", datos)

    embed = discord.Embed(
        title="✅ Tiempo Agregado",
        description=f"⏰ Se agregaron **{minutos} minutos** a {miembro.mention}",
        color=discord.Color.green()
    )
    embed.set_footer(text=f"Agregado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="resetalltimes", description="🔄 Resetear todos los tiempos (solo JEFES)")
async def resetalltimes(interaction: discord.Interaction):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    guardar_json("tiempos.json", {})

    embed = discord.Embed(
        title="🔄 Tiempos Reseteados",
        description="⚠️ Se han reseteado los tiempos de **todos** los usuarios.",
        color=discord.Color.orange()
    )
    embed.set_footer(text=f"Reseteado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="cleartime", description="⏰ Restar minutos a un usuario (solo JEFES)")
@app_commands.describe(
    miembro="Usuario al que se le restan minutos",
    minutos="Cantidad de minutos a restar"
)
async def cleartime(interaction: discord.Interaction, miembro: discord.Member, minutos: int):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    if minutos <= 0:
        embed = discord.Embed(
            title="❌ Error de entrada",
            description="Los minutos deben ser mayores a 0.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos = cargar_json("tiempos.json")
    user_id = str(miembro.id)

    if user_id not in datos:
        embed = discord.Embed(
            title="❌ Error",
            description="Ese usuario no tiene tiempo registrado.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    tiempo_actual = datos[user_id].get("minutos", 0)
    datos[user_id]["minutos"] = max(0, tiempo_actual - minutos)
    guardar_json("tiempos.json", datos)

    embed = discord.Embed(
        title="🗑️ Tiempo Restado",
        description=f"Se restaron **{minutos} minutos** a {miembro.mention}. Tiempo actual: **{datos[user_id]['minutos']} minutos**.",
        color=discord.Color.orange()
    )
    embed.set_footer(text=f"Restado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="resetall", description="🔄 Reiniciar todos los datos (solo JEFES)")
async def resetall(interaction: discord.Interaction):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Resetear todos los archivos
    guardar_json("tiempos.json", {})
    guardar_json("facturas.json", {})
    guardar_json("lavados.json", {"facturas": [], "contador": 0})

    embed = discord.Embed(
        title="🔄 Reinicio General Completado",
        description=(
            "🧾 **Todas las facturas han sido reseteadas.**\n"
            "⏱️ **Todos los tiempos han sido reseteados.**\n"
            "💰 **Todas las facturas de lavado han sido reseteadas.**\n\n"
            "🧼 ¡El sistema está limpio y listo para comenzar de nuevo!"
        ),
        color=discord.Color.dark_blue()
    )
    embed.set_footer(text=f"Reiniciado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

# === COMANDOS ADICIONALES DE FACTURACIÓN ===
@bot.tree.command(name="clearfactura", description="🧾 Restar monto de facturación a un usuario (solo JEFES)")
@app_commands.describe(
    miembro="Usuario al que se le restará monto",
    monto="Monto a restar, debe ser mayor a 0"
)
async def clearfactura(interaction: discord.Interaction, miembro: discord.Member, monto: int):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    if monto <= 0:
        embed = discord.Embed(
            title="❌ Error de monto",
            description="El monto debe ser mayor a 0.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos = cargar_json("facturas.json")
    user_id = str(miembro.id)

    if user_id not in datos:
        embed = discord.Embed(
            title="❌ Error",
            description="Ese usuario no tiene facturación registrada.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos[user_id]["total"] = max(0, datos[user_id]["total"] - monto)
    guardar_json("facturas.json", datos)

    embed = discord.Embed(
        title="🧹 Facturación Actualizada",
        description=f"Se restaron {formatear_monto(monto)} de la facturación de {miembro.mention}. Nuevo total: {formatear_monto(datos[user_id]['total'])}.",
        color=discord.Color.orange()
    )
    embed.set_footer(text=f"Restado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="clearallfacturas", description="🧹 Borrar todas las facturas (solo JEFES)")
async def clearallfacturas(interaction: discord.Interaction):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos = cargar_json("facturas.json")
    if not datos:
        embed = discord.Embed(
            title="❌ Error",
            description="No hay facturas para borrar.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    guardar_json("facturas.json", {})

    embed = discord.Embed(
        title="🧹 Facturas Borradas",
        description="Se han borrado todas las facturas de todos los usuarios.",
        color=discord.Color.orange()
    )
    embed.set_footer(text=f"Borrado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

# === COMANDOS ADICIONALES DE LAVADO ===
@bot.tree.command(name="editlavado", description="✏️ Editar una factura de lavado (solo JEFES)")
@app_commands.describe(
    numero="Número de la factura a editar",
    nuevo_monto="Nuevo monto de la factura",
    nuevo_porcentaje="Nuevo porcentaje (opcional, entre 0 y 100)"
)
async def editlavado(interaction: discord.Interaction, numero: int, nuevo_monto: int, nuevo_porcentaje: int = None):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    data = cargar_json("lavados.json", {"facturas": [], "contador": 0})
    factura = next((f for f in data.get("facturas", []) if f["numero"] == numero), None)
    if not factura:
        embed = discord.Embed(
            title="❌ Error",
            description="No se encontró la factura.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    if nuevo_monto <= 0:
        embed = discord.Embed(
            title="❌ Error",
            description="El monto debe ser mayor a 0.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    factura["monto"] = nuevo_monto
    if nuevo_porcentaje is not None:
        if 0 <= nuevo_porcentaje <= 100:
            factura["porcentaje"] = nuevo_porcentaje
        else:
            embed = discord.Embed(
                title="❌ Error",
                description="El porcentaje debe estar entre 0 y 100.",
                color=discord.Color.red()
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return

    guardar_json("lavados.json", data)

    tu_ganancia = int(factura["monto"] * factura["porcentaje"] / 100)
    ganancia_cliente = factura["monto"] - tu_ganancia

    embed = discord.Embed(
        title="📝 Edición de Factura de Lavado",
        description=(
            f"📄 **Número de factura:** {factura['numero']}\n\n"
            f"💰 **Monto actualizado:** {formatear_monto(factura['monto'])}\n"
            f"💵 **Porcentaje actual:** {factura['porcentaje']}%\n\n"
            "💱 **Factura editada correctamente**\n\n"
            f"💵 **Tu comisión:** {formatear_monto(tu_ganancia)}\n"
            f"💵 **Lo que se queda la persona:** {formatear_monto(ganancia_cliente)}"
        ),
        color=discord.Color.orange()
    )
    embed.set_footer(text=f"Editado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="resetlavados", description="💥 Reiniciar todos los lavados (solo JEFES)")
async def resetlavados(interaction: discord.Interaction):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    data = {"facturas": [], "contador": 0}
    guardar_json("lavados.json", data)

    embed = discord.Embed(
        title="💥 Reinicio de Lavados",
        description=(
            "💰💱 **ESTAMOS VACIANDO LAS CUENTAS...**\n\n"
            "🏦 **BORRANDO HISTORIAL BANCARIO...**\n\n"
            "🏦✔️ **LISTO, EL BANCO NO SE DARA CUENTA NUNCA DE LO QUE HICIMOS ESTA SEMANA...**\n\n"
            "🏦💱 **FACTURAS NUEVAMENTE EN 0**"
        ),
        color=discord.Color.red()
    )
    embed.set_footer(text=f"Reiniciado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

# === COMANDOS DE ESTADÍSTICAS ===
@bot.tree.command(name="allfacturas", description="📊 Mostrar suma total de todas las facturas (solo JEFES)")
async def allfacturas(interaction: discord.Interaction):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    datos = cargar_json("facturas.json")
    total_general = 0
    for user_id, info in datos.items():
        total_general += info.get("total", 0)

    embed = discord.Embed(
        title="📊 Suma Total de Facturas",
        description=f"🧾 El total facturado por **todos** los usuarios es: {formatear_monto(total_general)}",
        color=discord.Color.blue()
    )
    embed.set_footer(text=f"Solicitado por {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="viewall", description="📊 Vista general de facturación y lavado (solo JEFES)")
async def viewall(interaction: discord.Interaction):
    if not verificar_rol(interaction, "JEFES"):
        embed = discord.Embed(
            title="❌ Permiso denegado",
            description="Solo los miembros con el rol **JEFES** pueden usar este comando.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Cargar datos de facturación
    facturas = cargar_json("facturas.json")
    cantidad_facturas = sum(user.get("cantidad", 0) for user in facturas.values())
    total_facturado = sum(user.get("total", 0) for user in facturas.values())

    # Cargar datos de lavados
    lavados = cargar_json("lavados.json", {"facturas": [], "contador": 0})
    cantidad_lavados = len(lavados.get("facturas", []))
    total_comisiones_lavado = 0

    for f in lavados.get("facturas", []):
        monto = f.get("monto", 0)
        porcentaje = f.get("porcentaje", 0)
        comision = int(monto * porcentaje / 100)
        total_comisiones_lavado += comision

    # Totales combinados
    cantidad_total_facturas = cantidad_facturas + cantidad_lavados
    dinero_total = total_facturado + total_comisiones_lavado

    embed = discord.Embed(
        title="📊 **VISTA GENERAL COMPLETA**",
        description=(
            f"```md\n# RESUMEN TOTAL DEL SISTEMA\n```\n"
            f"📈 **Información completa de facturación y lavado:**"
        ),
        color=discord.Color.purple()
    )
    
    # Estadísticas de facturas
    embed.add_field(
        name="🧾 **SISTEMA DE FACTURACIÓN**",
        value=(
            f"```\n"
            f"📄 Facturas normales: {cantidad_facturas}\n"
            f"💰 Total facturado: {formatear_monto(total_facturado)}\n"
            f"📊 Promedio por factura: {formatear_monto(int(total_facturado / cantidad_facturas)) if cantidad_facturas > 0 else '$0'}\n"
            f"```"
        ),
        inline=False
    )
    
    # Estadísticas de lavado
    embed.add_field(
        name="💱 **SISTEMA DE LAVADO**",
        value=(
            f"```\n"
            f"📄 Facturas de lavado: {cantidad_lavados}\n"
            f"💰 Comisiones totales: {formatear_monto(total_comisiones_lavado)}\n"
            f"📊 Promedio por lavado: {formatear_monto(int(total_comisiones_lavado / cantidad_lavados)) if cantidad_lavados > 0 else '$0'}\n"
            f"```"
        ),
        inline=False
    )
    
    # Totales combinados
    embed.add_field(
        name="🏦 **TOTALES COMBINADOS**",
        value=(
            f"```md\n"
            f"📄 Total de facturas: {cantidad_total_facturas}\n"
            f"💰 Dinero total generado: {formatear_monto(dinero_total)}\n"
            f"📈 Eficiencia del sistema: {(cantidad_total_facturas / (cantidad_total_facturas + 1)) * 100:.1f}%\n"
            f"```"
        ),
        inline=False
    )
    
    # Análisis de rendimiento
    if dinero_total > 0:
        porcentaje_facturas = (total_facturado / dinero_total) * 100
        porcentaje_lavado = (total_comisiones_lavado / dinero_total) * 100
        
        embed.add_field(
            name="📈 **ANÁLISIS DE RENDIMIENTO**",
            value=(
                f"```\n"
                f"📊 Facturación: {porcentaje_facturas:.1f}% del total\n"
                f"📊 Lavado: {porcentaje_lavado:.1f}% del total\n"
                f"📅 Última actualización: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
                f"```"
            ),
            inline=False
        )
    
    embed.add_field(
        name="🎯 **CONCLUSIÓN**",
        value=(
            f"```md\n"
            f"> Sistema funcionando al {(cantidad_total_facturas / (cantidad_total_facturas + 1)) * 100:.1f}%\n"
            f"> Rendimiento: {'EXCELENTE' if dinero_total > 1000000 else 'BUENO' if dinero_total > 100000 else 'REGULAR'}\n"
            f"> Estado: OPERATIVO\n"
            f"```"
        ),
        inline=False
    )
    
    embed.set_footer(text=f"📊 Vista general solicitada por {interaction.user.display_name}", icon_url=interaction.user.avatar.url if interaction.user.avatar else None)
    embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
    await interaction.response.send_message(embed=embed)

# === COMANDO DE EMBED CON IMAGEN ===
@bot.tree.command(name="embedimage", description="🖼️ Crear un embed con imagen")
@app_commands.describe(
    titulo="Título del embed",
    descripcion="Descripción del embed",
    url_imagen="URL directa de la imagen (.png, .jpg, .jpeg, .gif, .webp)"
)
async def embedimage(interaction: discord.Interaction, titulo: str, descripcion: str, url_imagen: str):
    if not url_imagen.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".webp")):
        embed = discord.Embed(
            title="❌ URL inválida",
            description="La URL debe ser directa a una imagen (.png, .jpg, .gif, etc).",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    embed = discord.Embed(
        title=titulo,
        description=descripcion,
        color=discord.Color.blurple()
    )
    embed.set_image(url=url_imagen)

    await interaction.response.send_message(embed=embed)

# === COMANDOS DE SANCIONES (SLASH) ===
@bot.tree.command(name="strike", description="❌ Dar strike a un usuario")
@app_commands.describe(
    miembro="Usuario al que se le dará el strike",
    motivo="Motivo del strike"
)
async def strike(interaction: discord.Interaction, miembro: discord.Member, motivo: str):
    datos = cargar_json("tiempos.json")
    user_id = str(miembro.id)

    # Sumar 1 strike
    datos.setdefault(user_id, {})
    datos[user_id]["strikes"] = datos[user_id].get("strikes", 0) + 1
    strikes = datos[user_id]["strikes"]

    guardar_json("tiempos.json", datos)

    canal_sanciones = discord.utils.get(interaction.guild.channels, name="🔴sanciones🔴")
    if not canal_sanciones:
        embed = discord.Embed(
            title="❌ Error",
            description="No se encontró el canal 🔴sanciones🔴.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    embed = discord.Embed(
        title="❌ **SANCIÓN: STRIKE APLICADO**",
        description=(
            f"```md\n# STRIKE REGISTRADO\n```\n"
            f"👤 **Miembro sancionado:** {miembro.mention}\n"
            f"📝 **Motivo:** {motivo}\n\n"
            f"📛 **STRIKES ACTUALES:** `{strikes}/3`\n\n"
            f"⚠️ **Información importante:**\n"
            f"• Puedes apelar en tu **bitácora**\n"
            f"• Menciona a **jefes** y **supervisores**\n"
            f"• 3 strikes = expulsión automática"
        ),
        color=discord.Color.dark_red()
    )
    embed.add_field(
        name="📊 **ESTADO DE SANCIONES**",
        value=(
            f"```\n"
            f"❌ Strikes: {strikes}/3\n"
            f"⚠️ Estado: {'CRÍTICO' if strikes >= 2 else 'ADVERTENCIA' if strikes == 1 else 'NORMAL'}\n"
            f"📅 Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
            f"```"
        ),
        inline=False
    )
    embed.set_footer(
        text=f"❌ Strike registrado por: {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=miembro.avatar.url if miembro.avatar else None)

    await canal_sanciones.send(embed=embed)
    
    # Confirmación para el usuario que ejecutó el comando
    confirm_embed = discord.Embed(
        title="✅ Strike Registrado",
        description=f"Se ha registrado un strike para {miembro.mention}",
        color=discord.Color.green()
    )
    await interaction.response.send_message(embed=confirm_embed, ephemeral=True)

@bot.tree.command(name="warn", description="⚠️ Dar warn a un usuario")
@app_commands.describe(
    miembro="Usuario al que se le dará el warn",
    motivo="Motivo del warn"
)
async def warn(interaction: discord.Interaction, miembro: discord.Member, motivo: str):
    datos = cargar_json("tiempos.json")
    user_id = str(miembro.id)

    datos.setdefault(user_id, {})
    datos[user_id]["warns"] = datos[user_id].get("warns", 0) + 1
    warns = datos[user_id]["warns"]

    # Recalcular strikes
    strikes = warns // 3
    datos[user_id]["strikes"] = strikes

    guardar_json("tiempos.json", datos)

    canal = discord.utils.get(interaction.guild.channels, name="🔴sanciones🔴")
    if not canal:
        embed = discord.Embed(
            title="❌ Error",
            description="No se encontró el canal 🔴sanciones🔴.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    embed = discord.Embed(
        title="⚠️ **SANCIÓN: WARN APLICADO**",
        description=(
            f"```md\n# WARN REGISTRADO\n```\n"
            f"👤 **Miembro sancionado:** {miembro.mention}\n"
            f"📝 **Motivo:** {motivo}\n\n"
            f"📛 **WARNS ACTUALES:** `{warns}/3`\n"
            f"❌ **STRIKES ACTUALES:** `{strikes}/3`\n\n"
            f"⚠️ **Información importante:**\n"
            f"• 3 warns = 1 strike automático\n"
            f"• Puedes apelar en tu **bitácora**\n"
            f"• Menciona a **jefes** y **supervisores**"
        ),
        color=discord.Color.orange()
    )
    embed.add_field(
        name="📊 **ESTADO DE SANCIONES**",
        value=(
            f"```\n"
            f"⚠️ Warns: {warns}/3\n"
            f"❌ Strikes: {strikes}/3\n"
            f"⚠️ Estado: {'CRÍTICO' if warns >= 2 else 'ADVERTENCIA' if warns == 1 else 'NORMAL'}\n"
            f"📅 Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
            f"```"
        ),
        inline=False
    )
    embed.set_footer(
        text=f"⚠️ Warn registrado por: {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=miembro.avatar.url if miembro.avatar else None)

    await canal.send(embed=embed)
    
    # Confirmación para el usuario que ejecutó el comando
    confirm_embed = discord.Embed(
        title="✅ Warn Aplicado",
        description=f"Se ha aplicado un warn a {miembro.mention}",
        color=discord.Color.green()
    )
    await interaction.response.send_message(embed=confirm_embed, ephemeral=True)

@bot.tree.command(name="clearwarn", description="🟢 Quitar warns a un usuario")
@app_commands.describe(
    miembro="Usuario al que se le quitarán los warns",
    cantidad="Cantidad de warns a quitar",
    motivo="Motivo de la remoción"
)
async def clearwarn(interaction: discord.Interaction, miembro: discord.Member, cantidad: int, motivo: str):
    datos = cargar_json("tiempos.json")
    user_id = str(miembro.id)

    # Verificar si tiene warns
    warns_actuales = datos.get(user_id, {}).get("warns", 0)
    if warns_actuales == 0:
        embed = discord.Embed(
            title="ℹ️ Información",
            description=f"{miembro.mention} no tiene warns registrados.",
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Ajustar cantidad de warns sin que baje de 0
    nuevos_warns = max(0, warns_actuales - cantidad)
    datos.setdefault(user_id, {})["warns"] = nuevos_warns

    # Recalcular strikes (cada 3 warns = 1 strike)
    nuevos_strikes = nuevos_warns // 3
    datos[user_id]["strikes"] = nuevos_strikes

    guardar_json("tiempos.json", datos)

    # Buscar canal de sanciones
    canal_sanciones = discord.utils.get(interaction.guild.channels, name="🔴sanciones🔴")
    if not canal_sanciones:
        embed = discord.Embed(
            title="❌ Error",
            description="No se encontró el canal 🔴sanciones🔴.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Crear embed
    embed = discord.Embed(
        title="🟢 **SANCIÓN: WARN REMOVIDO**",
        description=(
            f"```md\n# WARN ELIMINADO\n```\n"
            f"👤 **Miembro beneficiado:** {miembro.mention}\n"
            f"📝 **Motivo de remoción:** {motivo}\n\n"
            f"📉 **Cantidad removida:** `{cantidad}` warns\n"
            f"📛 **WARNS ACTUALES:** `{nuevos_warns}/3`\n"
            f"❌ **STRIKES ACTUALES:** `{nuevos_strikes}/3`\n\n"
            f"✅ **Estado:** Warn removido exitosamente"
        ),
        color=discord.Color.green()
    )
    embed.add_field(
        name="📊 **ESTADO ACTUALIZADO**",
        value=(
            f"```\n"
            f"⚠️ Warns: {nuevos_warns}/3\n"
            f"❌ Strikes: {nuevos_strikes}/3\n"
            f"🟢 Estado: {'NORMAL' if nuevos_warns == 0 else 'ADVERTENCIA' if nuevos_warns <= 1 else 'CRÍTICO'}\n"
            f"📅 Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
            f"```"
        ),
        inline=False
    )
    embed.set_footer(
        text=f"🟢 Warn removido por: {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=miembro.avatar.url if miembro.avatar else None)

    await canal_sanciones.send(embed=embed)
    
    # Confirmación para el usuario que ejecutó el comando
    confirm_embed = discord.Embed(
        title="✅ Warns Removidos",
        description=f"Se han removido `{cantidad}` warns a {miembro.mention}",
        color=discord.Color.green()
    )
    await interaction.response.send_message(embed=confirm_embed, ephemeral=True)

@bot.tree.command(name="clearstrikes", description="🟢 Quitar strikes a un usuario")
@app_commands.describe(
    miembro="Usuario al que se le quitarán los strikes",
    cantidad="Cantidad de strikes a quitar",
    motivo="Motivo de la remoción"
)
async def clearstrikes(interaction: discord.Interaction, miembro: discord.Member, cantidad: int, motivo: str):
    datos = cargar_json("tiempos.json")
    user_id = str(miembro.id)

    # Verificar si el usuario tiene strikes
    strikes_actuales = datos.get(user_id, {}).get("strikes", 0)
    warns_actuales = datos.get(user_id, {}).get("warns", 0)

    if strikes_actuales == 0:
        embed = discord.Embed(
            title="ℹ️ Información",
            description=f"{miembro.mention} no tiene strikes registrados.",
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Calcular nuevos valores
    nuevos_strikes = max(0, strikes_actuales - cantidad)
    warns_a_restar = cantidad * 3
    nuevos_warns = max(0, warns_actuales - warns_a_restar)

    # Asegurar que el usuario tenga datos registrados
    datos.setdefault(user_id, {})
    datos[user_id]["strikes"] = nuevos_strikes
    datos[user_id]["warns"] = nuevos_warns
    guardar_json("tiempos.json", datos)

    # Buscar canal de sanciones
    canal = discord.utils.get(interaction.guild.channels, name="🔴sanciones🔴")
    if not canal:
        embed = discord.Embed(
            title="❌ Error",
            description="No se encontró el canal 🔴sanciones🔴.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Crear embed
    embed = discord.Embed(
        title="🟢 **SANCIÓN: STRIKE REMOVIDO**",
        description=(
            f"```md\n# STRIKE ELIMINADO\n```\n"
            f"👤 **Miembro beneficiado:** {miembro.mention}\n"
            f"📝 **Motivo de remoción:** {motivo}\n\n"
            f"📉 **STRIKES removidos:** `{cantidad}`\n"
            f"🧻 **WARNS eliminados por equivalencia:** `{warns_a_restar}`\n"
            f"📛 **WARNS ACTUALES:** `{nuevos_warns}/3`\n"
            f"❌ **STRIKES ACTUALES:** `{nuevos_strikes}/3`\n\n"
            f"✅ **Estado:** Strike removido exitosamente"
        ),
        color=discord.Color.green()
    )
    embed.add_field(
        name="📊 **ESTADO ACTUALIZADO**",
        value=(
            f"```\n"
            f"⚠️ Warns: {nuevos_warns}/3\n"
            f"❌ Strikes: {nuevos_strikes}/3\n"
            f"🟢 Estado: {'NORMAL' if nuevos_strikes == 0 else 'ADVERTENCIA' if nuevos_strikes <= 1 else 'CRÍTICO'}\n"
            f"📅 Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
            f"```"
        ),
        inline=False
    )
    embed.set_footer(
        text=f"🟢 Strike removido por: {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=miembro.avatar.url if miembro.avatar else None)

    await canal.send(embed=embed)
    
    # Confirmación para el usuario que ejecutó el comando
    confirm_embed = discord.Embed(
        title="✅ Strikes Removidos",
        description=f"Se han quitado `{cantidad}` strikes a {miembro.mention}",
        color=discord.Color.green()
    )
    await interaction.response.send_message(embed=confirm_embed, ephemeral=True)

# === COMANDO DE VERIFICACIÓN ===
class VerificacionView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="✅ Verificarse", style=discord.ButtonStyle.green, custom_id="verificarse")
    async def verify(self, interaction: discord.Interaction, button: discord.ui.Button):
        rol = discord.utils.get(interaction.guild.roles, name="en examen")
        if not rol:
            await interaction.response.send_message("❌ No se encontró el rol 'en examen'.", ephemeral=True)
            return

        if rol in interaction.user.roles:
            await interaction.response.send_message("Ya tienes el rol 'en examen'.", ephemeral=True)
        else:
            await interaction.user.add_roles(rol)
            # Guardar verificación
            datos = cargar_json("verificados.json")
            datos[str(interaction.user.id)] = {
                "usuario": str(interaction.user),
                "verificado_el": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            guardar_json("verificados.json", datos)
            
            await interaction.response.send_message("✅ ¡Te asignamos el rol 'en examen' correctamente!", ephemeral=True)

@bot.tree.command(name="enviarverificacion", description="📋 Enviar mensaje de verificación")
async def enviarverificacion(interaction: discord.Interaction):
    embed = discord.Embed(
        title="✅ **SISTEMA DE VERIFICACIÓN**",
        description=(
            f"```md\n# BIENVENIDO AL EQUIPO\n```\n"
            f"🎯 **Proceso de verificación para nuevos miembros:**\n\n"
            f"📋 **¿Qué necesitas hacer?**\n"
            f"• Toca el botón **'Verificarse'** de abajo\n"
            f"• Se te asignará automáticamente el rol **'en examen'**\n"
            f"• Podrás acceder a los canales de exámenes\n"
            f"• Formarás parte del equipo de **𝙩𝙚𝙦𝙪𝙞𝙡𝙖𝙡𝙖** 📖\n\n"
            f"⚠️ **Importante:** Solo puedes verificarte una vez.\n"
            f"🔄 **Estado:** Sistema operativo y listo para nuevos miembros."
        ),
        color=discord.Color.green()
    )
    
    embed.add_field(
        name="📝 **INFORMACIÓN ADICIONAL**",
        value=(
            f"```\n"
            f"✅ Verificación automática\n"
            f"🔒 Sistema seguro\n"
            f"📊 Registro de verificaciones\n"
            f"🕐 Última actualización: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
            f"```"
        ),
        inline=False
    )
    
    embed.set_footer(text="✅ Sistema de verificación - Equipo 𝙩𝙚𝙦𝙪𝙞𝙡𝙖𝙡𝙖", icon_url=bot.user.avatar.url if bot.user.avatar else None)
    embed.set_thumbnail(url=bot.user.avatar.url if bot.user.avatar else None)
    
    await interaction.response.send_message(embed=embed, view=VerificacionView())

# === COMANDO DE CERRAR BITÁCORA ===
@bot.tree.command(name="cerrarbitacora", description="🚨 Cierra la bitácora de un miembro y aplica sanción")
@app_commands.describe(miembro="Miembro al que se le cerrará la bitácora")
async def cerrarbitacora(interaction: discord.Interaction, miembro: discord.Member):
    datos = cargar_json("tiempos.json")
    user_id = str(miembro.id)

    if user_id not in datos or not datos[user_id].get("entrada"):
        embed = discord.Embed(
            title="❌ Error",
            description=f"{miembro.mention} no tiene una bitácora activa.",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Cerrar la entrada
    datos[user_id]["entrada"] = None

    # Sumar warn
    warns = datos[user_id].get("warns", 0) + 1
    datos[user_id]["warns"] = warns

    # Calcular strikes (cada 3 warns = 1 strike)
    strikes = warns // 3
    datos[user_id]["strikes"] = strikes

    guardar_json("tiempos.json", datos)

    # Canal de sanciones
    canal_sanciones = discord.utils.get(interaction.guild.channels, name="🔴sanciones🔴")
    if not canal_sanciones:
        embed = discord.Embed(
            title="❗ Error",
            description="No se encontró el canal 🔴sanciones🔴",
            color=discord.Color.red()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
        return

    # Crear embed de sanción
    embed = discord.Embed(
        title="🚨 **SANCIÓN: BITÁCORA CERRADA**",
        description=(
            f"```md\n# SANCIÓN AUTOMÁTICA\n```\n"
            f"👤 **Miembro sancionado:** {miembro.mention}\n"
            f"📝 **Motivo:** Bitácora cerrada por administrador\n\n"
            f"⚠️ **WARN AUTOMÁTICO:** `{warns}/3`\n"
            f"❌ **STRIKES ACTUALES:** `{strikes}/3`\n\n"
            f"🚨 **Razón:** Dejó bitácora abierta sin cerrar"
        ),
        color=discord.Color.red()
    )
    embed.add_field(
        name="📊 **ESTADO DE SANCIONES**",
        value=(
            f"```\n"
            f"⚠️ Warns: {warns}/3\n"
            f"❌ Strikes: {strikes}/3\n"
            f"🚨 Estado: {'CRÍTICO' if strikes >= 2 else 'ADVERTENCIA' if warns >= 2 else 'NORMAL'}\n"
            f"📅 Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
            f"```"
        ),
        inline=False
    )
    embed.add_field(
        name="💡 **INFORMACIÓN IMPORTANTE**",
        value=(
            f"```md\n"
            f"> Recuerda cerrar tu bitácora al terminar\n"
            f"> 3 warns = 1 strike automático\n"
            f"> Puedes apelar en tu bitácora\n"
            f"```"
        ),
        inline=False
    )
    embed.set_footer(
        text=f"🚨 Bitácora cerrada por: {interaction.user.display_name}",
        icon_url=interaction.user.avatar.url if interaction.user.avatar else None
    )
    embed.set_thumbnail(url=miembro.avatar.url if miembro.avatar else None)

    await canal_sanciones.send(embed=embed)
    await interaction.response.send_message(
        f"✅ Se ha cerrado la bitácora de {miembro.mention} y fue sancionado."
    )

# === INICIO DEL BOT ===
if __name__ == "__main__":
    print("🚀 Iniciando bot...")
    keep_alive()
    bot.run(os.getenv("DISCORD_TOKEN")) 