# Odoo 20 en local para SGE

Odoo 20 y PostgreSQL en Docker. Tú solo editas los ficheros de la carpeta `addons/`; Odoo los carga desde ahí.

## Requisitos

- Docker Desktop (Windows o Mac) o Docker Engine con el plugin Compose (Linux).
- Un IDE para tocar el código.

## 1. Arrancar

En la carpeta donde está este README:

```bash
docker compose up -d
```

La primera vez descarga las imágenes (unos 700 MB). Cuando termine, abre http://localhost:8069.

## 2. Crear la base de datos (solo la primera vez)

En la página de bases de datos de Odoo:

| Campo | Valor |
| --- | --- |
| Master password | `admin` |
| Database name | `aula` |
| Email | `admin` |
| Password | `admin` |
| Demo data | marcado |

## 3. Instalar tu módulo

Tu módulo es una carpeta dentro de `addons/` (por ejemplo `addons/tienda_discos`).

1. Entra en Odoo, activa el **modo desarrollador** (Ajustes → Activar el modo de desarrollador).
2. Ve a Aplicaciones → menú ⋮ → **Actualizar lista de aplicaciones**.
3. Busca tu módulo (quita el filtro «Aplicaciones» si no aparece) e instálalo.

## 4. Ciclo de trabajo: qué hacer tras cada cambio

| Has cambiado... | Qué hacer |
| --- | --- |
| Un fichero `.xml` de vistas | Nada: recarga la página del navegador (F5). Si no se ve, actualiza el módulo. |
| Un fichero `.py` | Reinicia Odoo: `docker compose restart odoo` |
| Campos nuevos, modelos nuevos, seguridad (`.csv`), datos o informes | Actualiza el módulo (abajo) |
| El `__manifest__.py` | Actualiza el módulo (abajo) |

**Actualizar el módulo `mi_modulo`:**

```bash
docker compose stop odoo
docker compose run --rm odoo odoo -d aula -u mi_modulo --stop-after-init
docker compose start odoo
```

Si no hay errores, el último mensaje del registro es `Modules loaded`.

## 5. Ver los errores

```bash
docker compose logs -f odoo
```

Pulsa Ctrl+C para salir de los logs. Las líneas importantes son las que empiezan por `ERROR` o `WARNING`, y el `Traceback` justo encima.

## 6. Lanzar los tests de tu módulo

```bash
docker compose run --rm odoo odoo -d test_mi_modulo -i mi_modulo --test-enable --test-tags=/mi_modulo --stop-after-init
```

Esto crea una base de datos aparte (`test_mi_modulo`), así que no toca tus datos. Al final debe decir `0 failed, 0 error(s)`.

## 7. Parar, reiniciar desde cero

| Quiero... | Comando |
| --- | --- |
| Parar Odoo | `docker compose down` |
| Volver a arrancar | `docker compose up -d` |
| Borrar TODO (bases de datos incluidas) y empezar de cero | `docker compose down -v` |

Tus ficheros de `addons/` no se borran nunca con estos comandos.

## Problemas frecuentes

| Síntoma | Causa y solución |
| --- | --- |
| `port is already allocated` | Otro programa usa el puerto 8069. Cambia `"8069:8069"` por `"8070:8069"` en `docker-compose.yml` y abre http://localhost:8070 |
| Mi módulo no aparece en Aplicaciones | Falta `__manifest__.py`, la carpeta no está dentro de `addons/`, o no has actualizado la lista de aplicaciones |
| `Invalid view type` o error al instalar | Lee el `Traceback` de los logs: la última línea dice qué fichero y qué línea fallan |
| Cambié un `.py` y no hace nada | Falta reiniciar: `docker compose restart odoo` |
| Docker no arranca en Windows | Comprueba que Docker Desktop está abierto y que WSL 2 está activado |
