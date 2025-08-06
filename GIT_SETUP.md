# 🚀 Configuración con Git - Bot de Discord

## 📋 Pasos para usar Git

### 1. **Crear repositorio en GitHub**

1. Ve a [GitHub](https://github.com) y crea un nuevo repositorio
2. Nombra tu repositorio (ej: `discord-bot-gestion`)
3. **NO** inicialices con README, .gitignore o licencia
4. Copia la URL del repositorio

### 2. **Inicializar Git localmente**

```bash
# En tu carpeta del proyecto
git init
git add .
git commit -m "🎉 Bot de Discord - Sistema de Gestión Empresarial"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
git push -u origin main
```

### 3. **Para otros usuarios (clonar)**

```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
```

## 🔧 Configuración después de clonar

### **Para Replit:**
1. Crea nuevo proyecto en Replit
2. Ve a "Version Control" → "Import from GitHub"
3. Pega la URL de tu repositorio
4. Configura variables en "Secrets"
5. ¡Ejecuta!

### **Para instalación local:**
```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
pip install -r requirements.txt
cp env_example.txt .env
# Edita .env con tu token
python bot_main.py
```

## 📁 Estructura del repositorio

```
discord-bot/
├── 📄 bot_main.py              # Bot principal
├── 📄 config.py                # Configuración
├── 📄 requirements.txt         # Dependencias
├── 📄 env_example.txt          # Variables de ejemplo
├── 📄 .replit                  # Configuración Replit
├── 📄 replit.nix               # Dependencias sistema
├── 📄 .gitignore               # Archivos ignorados
├── 📄 LICENSE                  # Licencia MIT
├── 📄 README.md                # Documentación completa
├── 📄 INSTRUCCIONES_RAPIDAS.md # Guía rápida
└── 📄 GIT_SETUP.md             # Esta guía
```

## 🎯 Ventajas de usar Git

- ✅ **Control de versiones** - Historial de cambios
- ✅ **Colaboración** - Múltiples desarrolladores
- ✅ **Backup** - Código seguro en la nube
- ✅ **Deployment fácil** - Clonar y listo
- ✅ **Profesional** - Estándar de la industria

## 🚨 Archivos que NO se suben

El `.gitignore` protege estos archivos:
- `.env` - Variables sensibles
- `*.json` - Datos del bot
- `*.log` - Logs del sistema
- `__pycache__/` - Cache de Python
- `venv/` - Entornos virtuales

## 📞 Comandos Git útiles

```bash
# Ver estado
git status

# Ver cambios
git diff

# Agregar cambios
git add .

# Hacer commit
git commit -m "Descripción del cambio"

# Subir cambios
git push

# Actualizar repositorio
git pull
```

---

**¡Tu bot está listo para ser compartido profesionalmente! 🎉** 