import re

# Leer el archivo
with open(r"d:\CURSOS 2025\ORACLE ONE\HACKATON ONE\APP\OTRA VERSION\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Cambio 1: Agregar dueDateHtml en la tarjeta
old_pattern1 = r'(<div class="text-sm font-medium text-gray-100 mb-3">\$\{task\.title\}</div>)'
new_pattern1 = r'<div class="text-sm font-medium text-gray-100 mb-2">${task.title}</div>\n                        ${dueDateHtml ? `<div class="mb-2">${dueDateHtml}</div>` : \'\'}'
content = re.sub(old_pattern1, new_pattern1, content)

# Cambio 2: Mostrar contador de archivos adjuntos
old_pattern2 = r"task\.attachments && task\.attachments\.length \? '<i data-lucide=\"paperclip\" class=\"w-3\.5 h-3\.5\"></i>' : ''"
new_pattern2 = r"task.attachments && task.attachments.length ? `<span class=\"text-xs flex items-center gap-0.5\"><i data-lucide=\"paperclip\" class=\"w-3.5 h-3.5\"></i>${task.attachments.length}</span>` : ''"
content = re.sub(old_pattern2, new_pattern2, content)

# Guardar el archivo
with open(r"d:\CURSOS 2025\ORACLE ONE\HACKATON ONE\APP\OTRA VERSION\index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("✅ Cambios aplicados correctamente!")
print("- Agregada visualización de fechas de vencimiento")
print("- Agregado contador de archivos adjuntos")
