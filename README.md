# 📋 TaskFlow - Gestión de Tareas Colaborativa

<div align="center">

![TaskFlow Banner](https://github.com/user-attachments/assets/0aa67016-6eaf-458a-adb2-6e31a0763ed6)

**Aplicación web moderna para gestión de tareas en equipo con drag & drop, autenticación y persistencia local.**

[![GitHub Pages](https://img.shields.io/badge/Deploy-GitHub%20Pages-success)](https://pages.github.com/)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![Vanilla JS](https://img.shields.io/badge/JavaScript-Vanilla-F7DF1E?logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS-38B2AC?logo=tailwind-css&logoColor=white)](https://tailwindcss.com)

</div>

---

## ✨ Características

### 🎯 Gestión de Tareas
- ✅ Crear, editar y eliminar tareas
- 🏷️ Etiquetas personalizables con colores
- 📝 Descripciones enriquecidas
- ☑️ Checklists con barra de progreso
- 👥 Asignación de miembros
- 📅 Fechas de vencimiento
- 🔍 Búsqueda en tiempo real

### 🎨 Interfaz Moderna
- 🌙 Tema oscuro profesional
- ✨ Efectos glassmorphism
- 🎭 Animaciones fluidas
- 📱 Diseño responsive
- 🎉 Confetti al completar tareas
- 🔔 Sistema de notificaciones toast

### 🔐 Sistema de Autenticación
- 👑 Rol de administrador
- 👤 Usuarios con claves de acceso
- 🔒 Gestión de permisos
- 💾 Persistencia en localStorage

### 🎯 Drag & Drop
- 📊 Reordenar columnas
- 🔄 Mover tareas entre listas
- 📱 Soporte táctil para móviles
- ⚡ Animaciones suaves

### ⏱️ Countdown Timer
- ⏰ Temporizador de evento en tiempo real
- 📅 Configurable por el administrador
- 🎯 Seguimiento de deadlines

---

## 🚀 Inicio Rápido

### Despliegue en GitHub Pages (Recomendado)

**No requiere instalación ni compilación. Solo HTML, CSS y JavaScript.**

1. **Fork o descarga** este repositorio
2. **Sube** el archivo `index.html` a tu repositorio
3. **Activa GitHub Pages**:
   - Ve a Settings → Pages
   - Selecciona la rama `main` y carpeta `/ (root)`
   - Guarda y espera el despliegue
4. **Accede** a tu app en: `https://tu-usuario.github.io/tu-repo`

### Ejecución Local

#### Opción 1: Abrir directamente
```bash
# Simplemente abre index.html en tu navegador
open index.html  # macOS
start index.html # Windows
xdg-open index.html # Linux
```

#### Opción 2: Servidor local (recomendado para desarrollo)
```bash
# Con Python 3
python -m http.server 3000

# Con Node.js
npx http-server -p 3000

# Con PHP
php -S localhost:3000
```

Luego abre: `http://localhost:3000`

---

## 📖 Guía de Uso

### Primer Inicio
1. Al abrir la aplicación por primera vez, se te pedirá crear una **cuenta de administrador**
2. Ingresa un nombre y una contraseña maestra
3. ¡Listo! Ya puedes empezar a usar TaskFlow

### Gestión de Usuarios (Solo Admin)
1. Haz click en **⚙️ Ajustes** (esquina superior derecha)
2. En la sección "Usuarios Autorizados", agrega nuevos usuarios con sus claves
3. Los usuarios podrán iniciar sesión con las credenciales asignadas

### Trabajar con Tareas
- **Crear lista**: Click en "+ Añadir Lista"
- **Crear tarea**: Click en "+ Añadir" dentro de una columna
- **Editar tarea**: Click en la tarjeta
- **Mover tarea**: Arrastra y suelta entre columnas
- **Completar**: Mueve a la última columna y disfruta del confetti 🎉

### Características de las Tareas
- **Título**: Editable inline
- **Descripción**: Texto completo con formato
- **Checklist**: Items marcables con progreso visual
- **Etiquetas**: Colores para categorización
- **Búsqueda**: Filtra tareas en tiempo real

---

## 🛠️ Stack Tecnológico

| Tecnología | Uso | CDN/Versión |
|------------|-----|-------------|
| **HTML5** | Estructura | Nativo |
| **CSS3** | Estilos base | Nativo |
| **Vanilla JavaScript** | Lógica | ES6+ |
| **Tailwind CSS** | Framework CSS | CDN 3.x |
| **Lucide Icons** | Iconografía | CDN Latest |
| **SortableJS** | Drag & Drop | v1.15.0 |
| **Canvas Confetti** | Efectos | v1.6.0 |
| **Google Fonts** | Tipografía | Inter + JetBrains Mono |

---

## 📁 Estructura del Proyecto

```
taskflow/
├── index.html          # Aplicación completa (HTML + CSS + JS)
├── README.md           # Esta documentación
├── .gitignore          # Archivos ignorados por Git
└── package.json        # (Opcional) Solo para desarrollo React
```

**Nota**: Solo necesitas `index.html` para que la aplicación funcione.

---

## 💾 Almacenamiento de Datos

TaskFlow utiliza **localStorage** del navegador para persistir datos:

- `tf_user` - Usuario actual
- `tf_auth` - Datos de autenticación
- `tf_data` - Tablero completo (tareas, columnas, etc.)
- `tf_config` - Configuración de la app

### Reset de Datos
Si necesitas resetear la aplicación:
```javascript
// Abre la consola del navegador (F12) y ejecuta:
localStorage.clear();
location.reload();
```

---

## 🎨 Personalización

### Colores del Tema
Edita las variables en la sección `<script>` de configuración de Tailwind:

```javascript
colors: {
    background: '#09090b',
    surface: '#18181b',
    border: '#27272a',
    primary: { DEFAULT: '#7c3aed', hover: '#6d28d9' },
    accent: { DEFAULT: '#06b6d4', hover: '#0891b2' }
}
```

### Agregar Etiquetas Predeterminadas
Modifica el array `DEFAULT_LABELS`:

```javascript
const DEFAULT_LABELS = [
    { id: 'l1', color: 'bg-indigo-600', text: 'Backend' },
    { id: 'l2', color: 'bg-cyan-600', text: 'Frontend' },
    // Agrega más aquí...
];
```

---

## 🌐 Compatibilidad de Navegadores

| Navegador | Versión Mínima |
|-----------|----------------|
| Chrome | 90+ |
| Firefox | 88+ |
| Safari | 14+ |
| Edge | 90+ |
| Opera | 76+ |

**Características requeridas**: ES6+, localStorage, CSS Grid, Flexbox

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si quieres mejorar TaskFlow:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

## 📝 Licencia

Este proyecto fue creado como parte del **Hackathon ONE de Oracle** y está disponible bajo licencia MIT.

---

## 🙏 Agradecimientos

- [Oracle ONE](https://www.oracle.com/education/oracle-next-education/) - Por el programa educativo
- [Tailwind CSS](https://tailwindcss.com) - Framework CSS
- [Lucide Icons](https://lucide.dev) - Librería de iconos
- [SortableJS](https://sortablejs.github.io/Sortable/) - Drag & Drop

---

## 📧 Contacto

¿Preguntas o sugerencias? Abre un issue en el repositorio.

---

<div align="center">

**Hecho con ❤️ para el Hackathon ONE**

⭐ Si te gusta el proyecto, ¡dale una estrella!

</div>
