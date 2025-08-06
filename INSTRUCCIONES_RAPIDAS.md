# 🚀 Instrucciones Rápidas - Bot de Discord

## ⚡ Configuración en 3 Pasos

### 1. **Para Replit (Recomendado)**
```
1. Sube todos los archivos a Replit
2. Ve a "Secrets" y agrega:
   DISCORD_TOKEN=tu_token_aqui
3. Haz clic en "Run"
```

### 2. **Para Instalación Local**
```bash
1. pip install -r requirements.txt
2. cp env_example.txt .env
3. Edita .env con tu token
4. python bot_main.py
```

## 🎯 Comandos Principales

### **Básicos**
- `/ping` - Estado del sistema
- `/ayuda` - Lista de comandos
- `/entrada` - Registrar entrada
- `/salida` - Registrar salida
- `/horas` - Ver tiempo trabajado

### **Facturación**
- `/factura <monto>` - Registrar factura
- `/facturas` - Ver resumen
- `/editfactura <monto>` - Editar última

### **Moderación**
- `/strike <usuario> <motivo>` - Dar strike
- `/warn <usuario> <motivo>` - Dar warn
- `/clearwarn <usuario> <cantidad> <motivo>` - Quitar warns

### **Administración (Solo JEFES)**
- `/addtime <usuario> <minutos>` - Agregar tiempo
- `/resetalltimes` - Resetear tiempos
- `/clearallfacturas` - Borrar facturas
- `/resetall` - Reiniciar todo

## ⚙️ Configuración Requerida

### **Roles en Discord**
- `JEFES` - Comandos administrativos
- `MODERADORES` - Comandos de moderación
- `USUARIOS` - Comandos básicos

### **Canales en Discord**
- `🔴sanciones🔴` - Notificaciones de sanciones
- `📋verificacion📋` - Sistema de verificación

## 🔧 Variables de Entorno

**Mínimo requerido:**
```env
DISCORD_TOKEN=tu_token_aqui
```

**Completo (opcional):**
```env
DISCORD_TOKEN=tu_token_aqui
FLASK_PORT=8080
FLASK_HOST=0.0.0.0
LOG_LEVEL=INFO
ENABLE_BACKUP=true
SECRET_KEY=clave_secreta_aleatoria
```

## 🚨 Problemas Comunes

### **Bot no responde**
- Verifica el token en .env/Secrets
- Asegúrate de que el bot esté invitado al servidor
- Revisa los logs en la consola

### **Comandos no aparecen**
- Verifica permisos de "Aplicar comandos"
- Espera 1-2 minutos para sincronización
- Reinicia el bot si es necesario

### **Errores de permisos**
- Verifica que existan los roles (JEFES, MODERADORES)
- Asegúrate de que el bot tenga permisos de administrador
- Verifica que el usuario tenga el rol correcto

## 📞 Soporte

1. Revisa los logs en la consola
2. Verifica la configuración de variables
3. Asegúrate de que el bot tenga todos los permisos
4. Consulta el README.md completo

---

**¡Listo para usar! 🎉** 