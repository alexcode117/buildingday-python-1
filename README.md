# 🐝 Tutorial de Blockchain Hive con Python

Este proyecto contiene ejemplos prácticos para interactuar con la blockchain de **Hive** usando Python. Es perfecto para principiantes que quieren aprender a trabajar con blockchain de manera práctica.

## 📚 ¿Qué es Hive?

**Hive** es una blockchain de código abierto diseñada para aplicaciones descentralizadas (dApps), con un enfoque especial en redes sociales y contenido. Es similar a Steem, pero completamente independiente.

### Conceptos básicos que debes conocer:

- **Bloques**: Son contenedores de transacciones que se agregan a la blockchain de forma secuencial.
- **Transacciones**: Representan acciones como transferencias de tokens, publicaciones, votos, etc.
- **Operaciones**: Son las acciones específicas dentro de una transacción (por ejemplo, una transferencia de tokens).
- **Posts**: Publicaciones que los usuarios crean en la plataforma.
- **Cuentas/Usuarios**: Las identidades en la blockchain que tienen balances y pueden realizar acciones.

## 🚀 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Python 3.7 o superior** ([Descargar Python](https://www.python.org/downloads/))
- **pip** (gerenciador de paquetes de Python, generalmente viene con Python)

Para verificar que tienes Python instalado, abre tu terminal/consola y ejecuta:

```bash
python --version
```

O en algunos sistemas:

```bash
python3 --version
```

## 📦 Instalación

1. **Clona o descarga este proyecto** en tu computadora.

2. **Abre una terminal** en la carpeta del proyecto (carpeta `blockchain`).

3. **Instala las dependencias necesarias** ejecutando:

```bash
pip install -r requirements.txt
```

O si usas `pip3`:

```bash
pip3 install -r requirements.txt
```

> ⚠️ **Nota**: En Windows, puede que necesites usar `python -m pip install -r requirements.txt`

Esto instalará todas las librerías necesarias, incluyendo `beem`, que es la biblioteca principal para interactuar con Hive.

## 📁 Archivos del Proyecto

Este proyecto contiene 4 scripts de ejemplo:

### 1. `blockchain_streaming.py` - Streaming en tiempo real
Permite escuchar en tiempo real los bloques, operaciones y transacciones que ocurren en la blockchain de Hive.

### 2. `get_user.py` - Obtener información de usuario
Recupera toda la información de una cuenta específica de Hive (balance, reputación, estadísticas, etc.).

### 3. `get_post.py` - Obtener publicaciones
Obtiene los detalles de una publicación específica de Hive usando el autor y el permlink (identificador único del post).

### 4. `get_tx.py` - Obtener transacciones
Recupera los detalles de una transacción específica usando su ID (hash de la transacción).

## 🎯 Cómo Usar los Scripts

### Ejemplo 1: Obtener información de un usuario

1. Abre `get_user.py` con un editor de texto.
2. Cambia el valor de `username` en la línea 8 por el nombre de usuario que quieras consultar:
   ```python
   username = "joheredia21"  # Cambia esto por cualquier usuario de Hive
   ```
3. Ejecuta el script:
   ```bash
   python get_user.py
   ```

**¿Qué verás?** Información completa sobre la cuenta: balance, reputación, fecha de creación, número de posts, seguidores, etc.

---

### Ejemplo 2: Obtener una publicación

1. Abre `get_post.py`.
2. Cambia los valores de `author` y `permlink`:
   ```python
   author = "trinolazala"      # Nombre del autor
   permlink = "chichiriviche-venezuela"  # Identificador único del post
   ```
3. Ejecuta:
   ```bash
   python get_post.py
   ```

**💡 Tip**: Para encontrar un post en Hive, visita [hive.blog](https://hive.blog) y busca un post. La URL se verá así: `hive.blog/@autor/permlink`. Todo lo que está después de `@` es el autor, y lo que está después de la última `/` es el permlink.

---

### Ejemplo 3: Obtener una transacción

1. Abre `get_tx.py`.
2. Cambia el `txid` por el ID de una transacción real:
   ```python
   txid = "b67312c60e3d5dbaf6924b0af09bbdc96109c00b"
   ```
3. Ejecuta:
   ```bash
   python get_tx.py
   ```

**💡 Tip**: Puedes encontrar IDs de transacciones en exploradores de blockchain como [hiveblocks.com](https://hiveblocks.com) o [hive.ausbit.dev](https://hive.ausbit.dev).

---

### Ejemplo 4: Streaming en tiempo real (Avanzado)

Este script es más interesante pero requiere descomentar código. Te permite ver la blockchain en acción en tiempo real.

1. Abre `blockchain_streaming.py`.
2. **Para ver bloques en tiempo real**, descomenta las líneas 14-20:
   - Elimina las comillas triples `"""` al inicio (línea 14) y al final (línea 20).
   - Ejecuta: `python blockchain_streaming.py`
   - Verás cada nuevo bloque que se agrega a la blockchain con todos sus detalles.

3. **Para filtrar operaciones específicas**, descomenta las líneas 23-28 y modifica `opNames`:
   ```python
   # Para ver solo transferencias:
   for op in b.stream(opNames=["transfer"]):
   
   # Para ver solo custom_json (operaciones personalizadas):
   for op in b.stream(opNames=["custom_json"]):
   ```

4. **Para ver transacciones detalladas**, descomenta las líneas 32-44.

> ⚠️ **Advertencia**: El streaming puede generar MUCHA información. Presiona `Ctrl + C` para detenerlo cuando quieras.

## 🔧 Configuración de Nodos

Por defecto, todos los scripts usan el nodo público `https://api.hive.blog`. Si experimentas problemas de conexión o quieres usar otro nodo, puedes cambiarlo:

```python
h = Hive(node=["https://api.hive.blog"])  # Nodo por defecto
```

Algunos nodos alternativos:
- `https://api.openhive.network`
- `https://anyx.io`
- `https://rpc.ausbit.dev`

## 📝 Explicación de Código (Para Principiantes)

### Conexión a Hive

```python
from beem import Hive
h = Hive(node=["https://api.hive.blog"])
```

Esto crea una conexión con un nodo de Hive. Piensa en los nodos como servidores que almacenan toda la información de la blockchain.

### Blockchain Instance

```python
from beem.blockchain import Blockchain
b = Blockchain(h)
```

Esto crea una instancia que te permite interactuar con la blockchain: obtener bloques, transacciones, etc.

### Account (Cuenta)

```python
from beem.account import Account
account = Account(username, blockchain_instance=h)
```

Esto carga toda la información de un usuario específico en la blockchain.

### Comment (Post)

```python
from beem.comment import Comment
post = Comment(f"@{author}/{permlink}", blockchain_instance=h)
```

Esto carga una publicación específica. El formato `@autor/permlink` es la forma estándar de referenciar posts en Hive.

## 🐛 Solución de Problemas

### Error: "No module named 'beem'"
- **Solución**: Ejecuta `pip install -r requirements.txt` nuevamente. Asegúrate de estar en la carpeta correcta.

### Error: "Connection refused" o problemas de conexión
- **Solución**: Verifica tu conexión a internet. También puedes intentar cambiar el nodo (ver sección "Configuración de Nodos").

### El script no muestra nada o se queda colgado
- **Solución**: 
  - Asegúrate de haber descomentado el código correctamente (eliminado las `"""`).
  - Verifica que los nombres de usuario, permlinks o IDs de transacción sean correctos.
  - Algunos scripts pueden tardar unos segundos en conectarse.

### "NameError" o errores de sintaxis
- **Solución**: Verifica que no hayas eliminado comillas o corchetes por error al editar el código.

## 📖 Recursos Adicionales

- **Documentación de Beem**: [beem.readthedocs.io](https://beem.readthedocs.io/)
- **Explorador de Hive**: [hiveblocks.com](https://hiveblocks.com)
- **Foro de Hive**: [peakd.com](https://peakd.com)
- **Comunidad Hive**: [hive.blog](https://hive.blog)

## 🤝 Contribuciones

Si encuentras errores o tienes sugerencias para mejorar estos tutoriales, ¡las contribuciones son bienvenidas!

## ⚖️ Licencia

Este proyecto es educativo y de código abierto. Siéntete libre de usarlo y modificarlo para aprender.

## 🎓 Próximos Pasos

Una vez que te sientas cómodo con estos ejemplos, puedes intentar:

1. Crear un bot que escuche transferencias y registre información.
2. Construir una herramienta para analizar estadísticas de usuarios.
3. Desarrollar una aplicación que publique contenido automáticamente.
4. Explorar más operaciones disponibles en Hive (votos, delegaciones, etc.).

---

**¡Diviértete explorando la blockchain de Hive! 🚀**

