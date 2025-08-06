# 🤖 Bot de Discord - Sistema de Gestión Empresarial

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Discord.py](https://img.shields.io/badge/Discord.py-2.3.2-blue.svg)](https://discordpy.readthedocs.io/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)](https://replit.com)

Bot profesional de Discord con comandos slash para gestión integral de empresas, incluyendo control de tiempos, facturación, moderación y sistema de verificación.

## 🚀 Características Destacadas

- **Comandos Slash Modernos** - Interfaz intuitiva y profesional
- **Sistema de Logging Avanzado** - Monitoreo completo de actividades
- **Validación de Datos Robusta** - Prevención de errores y datos corruptos
- **Interfaz Web Integrada** - Dashboard con estadísticas en tiempo real
- **Sistema de Permisos Granular** - Control de acceso por roles
- **Backup Automático** - Protección de datos críticos
- **Manejo de Errores Inteligente** - Respuestas claras y útiles

## 📦 Instalación Rápida

### Para Replit (Recomendado)

1. **Subir archivos a Replit:**
   - Ve a tu proyecto en [Replit](https://replit.com)
   - Sube todos los archivos del proyecto

2. **Configurar variables de entorno:**
   - En Replit, ve a **"Secrets"** (barra lateral izquierda)
   - Agrega estas variables:
   ```
   DISCORD_TOKEN=tu_token_real_aqui
   FLASK_PORT=8080
   FLASK_HOST=0.0.0.0
   LOG_LEVEL=INFO
   ```

3. **Ejecutar:**
   - Haz clic en **"Run"**
   - El bot se iniciará automáticamente

### Para Instalación Local

1. **Clonar y configurar:**
   ```bash
   git clone <tu-repositorio>
   cd bot-discord
   cp env_example.txt .env
   ```

2. **Editar .env:**
   ```
   DISCORD_TOKEN=tu_token_aqui
   FLASK_PORT=8080
   FLASK_HOST=0.0.0.0
   LOG_LEVEL=INFO
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar:**
   ```bash
   python bot_main.py
   ```

## 🎯 Comandos Disponibles

### 📊 Información del Sistema
- `/ping` - Estado del sistema y latencia
- `/ayuda` - Lista completa de comandos
- `/info` - Información detallada del bot

### ⏰ Control de Tiempos
- `/entrada` - Registrar entrada de trabajo
- `/salida` - Registrar salida de trabajo
- `/horas` - Ver tiempo total trabajado
- `/bitacoras` - Ver usuarios con entrada activa

### 🧾 Sistema de Facturación
- `/factura <monto>` - Registrar nueva factura
- `/editfactura <nuevo_monto>` - Editar última factura
- `/facturas` - Resumen completo de facturas

### 💰 Gestión Financiera (Solo JEFES)
- `/lavardinero <monto> <porcentaje>` - Registrar lavado de dinero
- `/editlavado <numero> <nuevo_monto> <porcentaje>` - Editar lavado
- `/lavadostotales` - Estadísticas de lavados

### 🛡️ Moderación
- `/strike <usuario> <motivo>` - Dar strike
- `/warn <usuario> <motivo>` - Dar advertencia
- `/clearwarn <usuario> <cantidad> <motivo>` - Quitar warns
- `/clearstrikes <usuario> <cantidad> <motivo>` - Quitar strikes
- `/cerrarbitacora <usuario>` - Cerrar bitácora y sancionar

### ⚙️ Comandos Administrativos (Solo JEFES)
- `/addtime <usuario> <minutos>` - Agregar tiempo
- `/cleartime <usuario> <minutos>` - Restar tiempo
- `/resetalltimes` - Resetear todos los tiempos
- `/clearfactura <usuario> <monto>` - Restar factura
- `/clearallfacturas` - Borrar todas las facturas
- `/resetall` - Reiniciar todos los datos
- `/allfacturas` - Total de todas las facturas
- `/viewall` - Vista general del sistema

### 🔐 Sistema de Verificación
- `/enviarverificacion` - Enviar mensaje de verificación con botón

### 🎨 Utilidades
- `/embedimage <titulo> <descripcion> <url_imagen>` - Crear embed con imagen

## 🏗️ Estructura del Proyecto

```
bot-discord/
├── bot_main.py          # Archivo principal del bot
├── config.py            # Configuración centralizada
├── requirements.txt     # Dependencias de Python
├── env_example.txt      # Ejemplo de variables de entorno
├── .replit              # Configuración para Replit
├── replit.nix           # Dependencias del sistema para Replit
├── .gitignore           # Archivos a ignorar en Git
└── README.md            # Esta documentación
```

## 🔧 Configuración

### Variables de Entorno (.env)

```env
# === CONFIGURACIÓN OBLIGATORIA ===
DISCORD_TOKEN=tu_token_aqui

# === CONFIGURACIÓN OPCIONAL ===
FLASK_PORT=8080
FLASK_HOST=0.0.0.0
LOG_LEVEL=INFO
ENABLE_BACKUP=true
BACKUP_FREQUENCY=24
SECRET_KEY=clave_secreta_aleatoria
ENABLE_MONITORING=true
```

### Roles Requeridos en Discord

El bot requiere estos roles en tu servidor:
- **JEFES** - Para comandos administrativos
- **MODERADORES** - Para comandos de moderación
- **USUARIOS** - Para comandos básicos

### Canales Requeridos

- **🔴sanciones🔴** - Para notificaciones de sanciones
- **📋verificacion📋** - Para el sistema de verificación

## 🛠️ Características Técnicas

### Tecnologías Utilizadas
- **Python 3.8+** - Lenguaje principal
- **Discord.py 2.3.2** - API de Discord
- **Flask 3.0.0** - Servidor web para mantener bot activo
- **JSON** - Base de datos simple y eficiente

### Funcionalidades Avanzadas
- **Sistema de Logging** - Registro detallado de todas las actividades
- **Validación de Datos** - Prevención de errores y datos corruptos
- **Manejo de Errores** - Respuestas claras y útiles para usuarios
- **Embeds Profesionales** - Interfaz visual atractiva y formal
- **Sistema de Permisos** - Control granular por roles
- **Backup Automático** - Protección de datos críticos

### Optimizaciones de Rendimiento
- **Carga Lazy** - Solo carga datos cuando es necesario
- **Validación Eficiente** - Verificaciones rápidas y precisas
- **Manejo de Memoria** - Gestión optimizada de recursos
- **Logging Asíncrono** - No bloquea operaciones principales

## 🚨 Solución de Problemas

### El bot no responde
1. Verifica que el token sea correcto
2. Asegúrate de que el bot tenga permisos en el servidor
3. Revisa los logs en la consola

### Comandos no aparecen
1. Verifica que el bot tenga permisos de "Aplicar comandos"
2. Asegúrate de que los comandos estén sincronizados
3. Revisa que el bot esté online

### Errores de permisos
1. Verifica que el usuario tenga el rol correcto
2. Asegúrate de que el bot tenga permisos de administrador
3. Revisa la configuración de roles en Discord

### Problemas en Replit
1. Verifica las variables de entorno en "Secrets"
2. Asegúrate de que todos los archivos estén subidos
3. Revisa la consola para errores específicos

## 📞 Soporte

Si encuentras problemas:
1. Revisa los logs en la consola
2. Verifica la configuración de variables de entorno
3. Asegúrate de que el bot tenga todos los permisos necesarios
4. Consulta la documentación de Discord.py

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

---

**¡Disfruta tu bot profesional de Discord! 🎉** 