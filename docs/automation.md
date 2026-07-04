# 1. Inicialización del proyecto
openspec init --tools windsurf
openspec config profile core

# 2. Crear AGENTS.md en la raíz del repo
touch AGENTS.md

# 3. Verificar stores registrados (opcional, para proyectos con store remoto)
openspec store list --json

# 4. Creación del change
# Nota: el CLI local no usa --change. El nombre se pasa como argumento posicional.
openspec new change "<change-name>" --description "<description>" --json

# 5. Generación de artefactos SDD
# Reemplazar <change-name> por el nombre real del change.
openspec instructions proposal --change "<change-name>" --json
openspec instructions design --change "<change-name>" --json
openspec instructions specs --change "<change-name>" --json
openspec instructions tasks --change "<change-name>" --json

# 6. Revisión del estado del change
openspec status --change "<change-name>" --json
openspec show --change "<change-name>"
openspec list

# 7. Validación del change
# Nota: validate no usa --change; se pasa el nombre y el tipo.
openspec validate "<change-name>" --type change --json

# 8. Implementación asistida
openspec instructions apply --change "<change-name>" --json

# 9. Discovery / troubleshooting
openspec doctor
openspec context
openspec schemas
openspec templates