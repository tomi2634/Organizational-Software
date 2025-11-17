# 📁 ORGANIZADOR DE ARCHIVOS AUTOMÁTICO

Este script de Python organiza automáticamente los archivos de la carpeta donde se ejecuta, basándose en palabras clave definidas por el usuario. Mueve los archivos a subdirectorios específicos, haciendo la limpieza de descargas y documentos mucho más sencilla.

## 🚀 Requisitos

Necesitas tener **Python 3** instalado en tu sistema para ejecutar este programa.

## 📦 Instalación y Ejecución

No se requiere instalación de librerías externas, ya que utiliza módulos estándar de Python (`os`, `shutil`, `json`).

1.  **Guarda el Código:** Guarda el código proporcionado en un archivo llamado `ORGANIZADOR.py`.

2.  **Coloca el Archivo:** Mueve `ORGANIZADOR.py` a la carpeta que deseas organizar (por ejemplo, tu carpeta de Descargas).

3.  **Ejecuta:** Abre una terminal o línea de comandos en esa misma carpeta y ejecuta el script:

    ```bash
    python3 ORGANIZADOR.py
    ```

## ⚙️ Configuración y Persistencia

Una de las características clave de este organizador es que tu configuración es **permanente y modificable**.

-----

### 1\. Persistencia de la Configuración (config.json)

Al ejecutar el script por primera vez, se creará un archivo llamado `config.json` en la misma carpeta. Este archivo guarda tu diccionario de reglas:

  * **Estructura:** El diccionario se guarda como: `{ "Nombre del Directorio": "Palabra Clave de Búsqueda" }`

  * **Guardado Automático:** Cada vez que añades un nuevo directorio o modificas una palabra clave a través de las opciones del script, el archivo `config.json` se **actualiza automáticamente**, asegurando que tus reglas se conserven para la próxima vez que ejecutes el organizador.

-----

### 2\. Modificación de Reglas

Al iniciar el script, se te preguntará si deseas modificar la configuración:

1.  **Añadir Directorio Extra:** Te permite añadir un nuevo par `{"Nueva Carpeta": "Nueva Palabra"}`.
2.  **Modificar Palabra de Búsqueda:** Te permite cambiar la palabra clave asociada a un directorio existente.
      * **Búsqueda Insensible:** Puedes buscar la palabra clave sin preocuparte por mayúsculas o minúsculas (ej: buscar `"code"` encuentra la clave `"Code"`).

-----

## 🛠️ Cómo Funciona la Organización

1.  **Creación de Directorios:**
      * Crea una carpeta principal (por defecto, `DIRECTORIO PRINCIPAL`).
      * Crea subdirectorios dentro de esa carpeta principal basándose en las claves de tu diccionario (`Chatgpt`, `Cosas`, etc.).
2.  **Escaneo de Archivos:**
      * Escanea todos los archivos en la carpeta de ejecución.
      * **Ignora** el propio script, el archivo `config.json`, el directorio principal ya creado y las extensiones definidas en `EXTENSIONES_A_IGNORAR` (como `.py`).
3.  **Movimiento Inteligente:**
      * Para cada archivo, revisa si su nombre contiene alguna de las **Palabras Clave de Búsqueda** definidas en tu diccionario (ej: `"Code"`, `"oyo"`). La comparación no distingue entre mayúsculas y minúsculas.
      * Si se encuentra una coincidencia, el archivo se mueve a la carpeta correspondiente.
      * Ejemplo: Si el archivo se llama `Reporte Final CODE.pdf`, se moverá a la carpeta **`Chatgpt`** (porque la palabra clave es `"Code"`).
