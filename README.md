# Hello LANCTL

Plugin mínimo de ejemplo y plantilla para desarrollar extensiones de LANCTL.
Incluye un comando declarativo `hello-inventory`, que resume el inventario sin
realizar un escaneo de red. El código de activación escribe un mensaje de ejemplo.

```text
plugin/
  plugin.info       Identidad, versión, autor, compatibilidad y permisos
  main.exec         Activación y desactivación
  api/api.map       Definición del comando hello-inventory
tests/
  test_manifest.py  Comprobación del manifiesto y del punto de entrada
tools/
  build.py          Generación del paquete .lcp
dist/               Paquetes generados; ignorados por Git
```

## Desarrollo y empaquetado

Desde esta carpeta, con el repositorio de LANCTL como carpeta hermana:

```powershell
python -m pip install -e ../lanctl
python -m pip install -r requirements-dev.txt
python -m pytest tests
python tools/build.py
lanctl -plugin install dist/lanctl.example.hello-1.0.0.lcp
lanctl -plugin enable lanctl.example.hello --grant-all
lanip hello-inventory
```

El paquete se instala desactivado; la activación requiere conceder el permiso
`command.register`. El ejemplo utiliza el runtime `isolated` y no necesita
confianza para ejecutar código dentro del proceso principal de LANCTL.

## Instalación desde GitHub

Repositorio: [CctrGy/LANCTL.plugin-example.hello](https://github.com/CctrGy/LANCTL.plugin-example.hello).

Para instalar el contenido publicado:

```powershell
lanctl -plugin install https://github.com/CctrGy/LANCTL.plugin-example.hello
```

LANCTL descarga un commit concreto y convierte `plugin/` a `.lcp`, sin ejecutar
las herramientas de este repositorio. La conversión genera un paquete sin firma.
Puedes seleccionar una rama, un tag o un commit con `--ref`.

## Crear tu propio plugin

1. Copia este repositorio y renómbralo como `LANCTL.plugin-categoria.nombre`.
2. Cambia el ID de `plugin/plugin.info` a `lanctl.categoria.nombre`, junto con el
   nombre, autor, descripción, versión y compatibilidad.
3. Ajusta el código de `main.exec` y los identificadores, nombre del comando y
   acción de `api/api.map`.
4. Declara solo los permisos que necesita el plugin y ejecuta sus pruebas.

Los datos instalables adicionales van en `plugin/assets/`, `plugin/config/` o
`plugin/lib/`. Mantén las pruebas y herramientas fuera de `plugin/`. No publiques
claves, credenciales ni datos personales. Añade tu licencia antes de distribuir
el código.
