import re

# Leer el archivo
with open(r"d:\CURSOS 2025\ORACLE ONE\HACKATON ONE\APP\OTRA VERSION\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Agregar sección de fecha y archivos adjuntos antes del checklist
checklist_section = r'(\s+<!-- Checklist -->)'
new_sections = r'''
                            <!-- Fecha de Vencimiento -->
                            <div class="mb-6">
                                <h3 class="text-sm font-bold text-gray-500 uppercase mb-2 flex items-center gap-2"><i data-lucide="calendar" class="w-4 h-4"></i> Fecha de Vencimiento</h3>
                                <input type="datetime-local" value="${task.dueDate ? task.dueDate.slice(0,16) : ''}" onchange="AppState.board.tasks['${taskId}'].dueDate = this.value ? new Date(this.value).toISOString() : null; saveState(); renderColumns(); renderStatsWidget();" class="bg-black/20 border border-border rounded-lg px-3 py-2 text-sm text-white focus:border-primary outline-none [color-scheme:dark]" aria-label="Fecha de vencimiento">
                            </div>

                            <!-- Archivos Adjuntos -->
                            <div class="mb-8">
                                <div class="flex items-center justify-between mb-2">
                                    <h3 class="text-sm font-bold text-gray-500 uppercase flex items-center gap-2"><i data-lucide="paperclip" class="w-4 h-4"></i> Archivos Adjuntos</h3>
                                    <label class="bg-primary hover:bg-primary-hover text-white text-xs px-3 py-1.5 rounded cursor-pointer transition">
                                        <i data-lucide="upload" class="w-3 h-3 inline mr-1"></i> Subir
                                        <input type="file" class="hidden" onchange="window.attachFile('${taskId}', this)" accept="image/*,.pdf,.doc,.docx,.txt">
                                    </label>
                                </div>
                                <div id="attachments-list" class="space-y-2">
                                    ${(task.attachments || []).map((att, idx) => `
                                        <div class="bg-black/20 border border-border rounded-lg p-3 flex items-center gap-3 group">
                                            <i data-lucide="${att.type.startsWith('image/') ? 'image' : 'file-text'}" class="w-4 h-4 text-accent shrink-0"></i>
                                            <div class="flex-1 min-w-0">
                                                <div class="text-sm text-gray-200 truncate">${att.name}</div>
                                                <div class="text-xs text-gray-500">${(att.size / 1024).toFixed(1)} KB</div>
                                            </div>
                                            ${att.type.startsWith('image/') ? `<img src="${att.data}" class="w-12 h-12 rounded object-cover" alt="${att.name}">` : ''}
                                            <button onclick="window.downloadAttachment('${taskId}', ${idx})" class="text-gray-400 hover:text-primary p-1" title="Descargar"><i data-lucide="download" class="w-4 h-4"></i></button>
                                            <button onclick="window.deleteAttachment('${taskId}', ${idx})" class="text-gray-400 hover:text-red-400 p-1 opacity-0 group-hover:opacity-100" title="Eliminar"><i data-lucide="x" class="w-4 h-4"></i></button>
                                        </div>
                                    `).join('')}
                                </div>
                            </div>

\1'''

content = re.sub(checklist_section, new_sections, content, count=1)

# 2. Agregar funciones para manejar archivos al final antes del cierre del script
before_closing_script = r'(\s+// ==========================================\s+// 10\. INICIALIZACIÓN\s+// ==========================================)'
file_functions = r'''
        // ==========================================
        // FUNCIONES DE ARCHIVOS ADJUNTOS
        // ==========================================
        window.attachFile = function(taskId, input) {
            const file = input.files[0];
            if (!file) return;
            
            // Límite de 5MB
            if (file.size > 5 * 1024 * 1024) {
                showToast('Archivo muy grande (máx 5MB)', 'error');
                input.value = '';
                return;
            }

            const reader = new FileReader();
            reader.onload = function(e) {
                const task = AppState.board.tasks[taskId];
                if (!task.attachments) task.attachments = [];
                
                task.attachments.push({
                    name: file.name,
                    size: file.size,
                    type: file.type,
                    data: e.target.result,
                    date: new Date().toISOString()
                });
                
                saveState();
                logActivity('attach', `adjuntó "${file.name}" a la tarea "${task.title}"`, taskId);
                openCardModal(taskId);
                renderColumns();
                renderActivityWidget();
                showToast('Archivo adjuntado', 'success');
            };
            reader.readAsDataURL(file);
            input.value = '';
        };

        window.downloadAttachment = function(taskId, idx) {
            const att = AppState.board.tasks[taskId].attachments[idx];
            const a = document.createElement('a');
            a.href = att.data;
            a.download = att.name;
            a.click();
        };

        window.deleteAttachment = function(taskId, idx) {
            const task = AppState.board.tasks[taskId];
            if(confirm(`¿Eliminar "${task.attachments[idx].name}"?`)) {
                task.attachments.splice(idx, 1);
                saveState();
                openCardModal(taskId);
                renderColumns();
                showToast('Archivo eliminado', 'info');
            }
        };

\1'''

content = re.sub(before_closing_script, file_functions, content, count=1)

# Guardar
with open(r"d:\CURSOS 2025\ORACLE ONE\HACKATON ONE\APP\OTRA VERSION\index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("✅ Sistema de archivos agregado correctamente!")
print("- Selector de fecha de vencimiento")
print("- Sección de archivos adjuntos con Base64")
print("- Funciones de subir/descargar/eliminar archivos")
