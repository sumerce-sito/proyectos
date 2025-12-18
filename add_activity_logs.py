import re

# Leer el archivo
with open(r"d:\CURSOS 2025\ORACLE ONE\HACKATON ONE\APP\OTRA VERSION\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Agregar log al crear tarea
content = re.sub(
    r"(renderColumns\(\);\s+showToast\('Tarea creada', 'success'\);)",
    r"logActivity('create', `creó la tarea \"${title}\"`, id);\n                renderActivityWidget();\n                renderStatsWidget();\n                \1",
    content
)

# 2. Agregar log al eliminar tarea
content = re.sub(
    r"(renderColumns\(\);\s+showToast\('Tarea eliminada', 'info'\);)",
    r"logActivity('delete', `eliminó una tarea`);\n                renderActivityWidget();\n                renderStatsWidget();\n                \1",
    content
)

# 3. Agregar log y renderizar widgets cuando se mueve a completado (confetti)
content = re.sub(
    r"(confetti\({ \s+particleCount: 100,.*?\}\);)",
    r"\1\n                                logActivity('complete', `completó la tarea \"${AppState.board.tasks[taskId].title}\"`, taskId);\n                                renderActivityWidget();\n                                renderStatsWidget();",
    content,
    flags=re.DOTALL
)

# Guardar
with open(r"d:\CURSOS 2025\ORACLE ONE\HACKATON ONE\APP\OTRA VERSION\index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("✅ Logs de actividad integrados!")
print("- Log al crear tarea")
print("- Log al eliminar tarea") 
print("- Log al completar tarea (con confetti)")
