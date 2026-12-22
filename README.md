# Odoo 19 con Docker

## Requisitos

- Docker Desktop abierto, con el mensaje **Engine running**.
- Git.

## Pasos

**1. Clonar el repo y entrar a la carpeta**
```bash
git clone https://github.com/USUARIO/REPO.git
cd REPO
```

**2. Crear el archivo `.env`**
```bash
copy .env.example .env      # Windows
cp .env.example .env        # Linux / Mac
```

**3. Levantar Odoo**
```bash
docker compose up -d
```
La primera vez tarda unos minutos, porque descarga las imágenes. Para comprobar que esté corriendo, ejecutá `docker compose ps`: `db` y `odoo` tienen que aparecer en estado **Up**.

**4. Cargar la base de datos compartida**
1. Pedí el archivo de respaldo (`.zip`) a quien administra el proyecto.
2. Entrá a http://localhost:8069/web/database/manager.
3. Tocá **Restore Database**:
   - **Master Password:** inventá una y anotala.
   - **File:** elegí el `.zip`.
   - **Database Name:** `tesis`.
   - Marcá **This database was moved**.
4. Esperá a que termine.

**5. Entrar**

Abrí http://localhost:8069 e iniciá sesión con el email y la contraseña que te pasaron.

## Comandos útiles

| Acción | Comando |
|---|---|
| Prender | `docker compose start` |
| Apagar | `docker compose stop` |
| Ver los logs | `docker compose logs -f odoo` |

## Si algo falla

- **`read-only file system` o el comando se queda colgado:** cerrá Docker Desktop, ejecutá `wsl --shutdown` y volvé a abrirlo.
- **El puerto 8069 está ocupado:** en `.env`, poné `ODOO_PORT=8070` y entrá por http://localhost:8070.

> Cada uno trabaja sobre su propia copia de la base. Los cambios **no** se sincronizan entre computadoras.
