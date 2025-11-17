import os
import shutil
import json

def imprimir_banner_tz():
    
    banner = """

    ████████╗███████╗
    ╚══██╔══╝╚══███╔╝
       ██║     ███╔╝ 
       ██║    ███╔╝  
       ██║   ███████╗
       ╚═╝   ╚══════╝
        
          """
    
    print(banner)

imprimir_banner_tz()

# --- CONFIGURACION DEL USUARIO ---

DIRECTORIO_PRINCIPAL = "DIRECTORIO PRINCIPAL"
ARCHIVO_CONFIG = 'DICCIONARIO DE PALABRAS CLAVE' # Nombre del archivo de persistencia

# Diccionario por defecto (solo si no existe el archivo de configuracion)
DIRECTORIOS_Y_PALABRAS_DEFAULT = {
     # Izq. (Directorio nuevo) : Der. (Nombre a buscar) 
}

# Extensiones a ignorar (se saltan y no se mueven)
EXTENSIONES_A_IGNORAR = ['.py', '.ini', '.json']

# --- FUNCIONES DE PERSISTENCIA ---

def cargar_configuracion():
    """Carga el diccionario desde el archivo JSON o usa el valor por defecto."""
    if os.path.exists(ARCHIVO_CONFIG):
        with open(ARCHIVO_CONFIG, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                print("Error al leer el archivo de configuracion. Usando valores por defecto.")
                return DIRECTORIOS_Y_PALABRAS_DEFAULT
    return DIRECTORIOS_Y_PALABRAS_DEFAULT

def guardar_configuracion(data):
    """Guarda el diccionario actualizado en el archivo JSON."""
    with open(ARCHIVO_CONFIG, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"\nConfiguracion guardada en '{ARCHIVO_CONFIG}'")

# --- FUNCION PRINCIPAL ---

def organizar_archivos():
    # Crea los directorios y mueve los archivos segun las palabras clave
    
    # 1. CARGAR LA CONFIGURACION PERSISTENTE
    DIRECTORIOS_Y_PALABRAS = cargar_configuracion()
    
    diccionario_busqueda = {v.lower(): k for k, v in DIRECTORIOS_Y_PALABRAS.items()}

    print('|| ACLARACION ||')
    print('Si es la primera vez que se usa el software se deben crear subdirectorios con palabras clave')
    print(' ')
    
    directorios_extra = input('Quieres hacer un directorio extra o cambiar alguna palabra? 1.SI 2.NO: ')
    
    if directorios_extra == '1':
        
        print(' -- DIRECTORIOS EXTRA o PALABRA NUEVA --')
        print('1. DIRECTORIOS EXTRA')
        print('2. MODIFICAR PALABRA DE BUSQUEDA')
        
        opcion_de_pn = input('Elige una opcion (1 o 2): ')
        
        modifico_algo = False # Bandera para saber si guardar
        
        if opcion_de_pn == '1':

            nuevos_directorios_cant = int(input('Cuantos directorios extras quieres crear?: '))

            for i in range(nuevos_directorios_cant):

                nuevo_directorio = input('Dime el nombre de la nueva carpeta extra: ')
                nuevo_palabraClave = input('Dime la nueva palabra clave a buscar para colocar en la carpeta: ')
            
                DIRECTORIOS_Y_PALABRAS[nuevo_directorio] = nuevo_palabraClave
                modifico_algo = True
                print(f"Nuevo directorio '{nuevo_directorio}' y clave '{nuevo_palabraClave}' añadidos permanentemente.")
            
        elif opcion_de_pn == '2':
            
            print(' -- DICCIONARIO ACTUAL --')
            
            # enumerate() para un contador limpio
            for numero, (clave, valor) in enumerate(DIRECTORIOS_Y_PALABRAS.items()):
                # Mostramos la clave y el valor (la palabra de busqueda)
                print(f'{numero}. Carpeta: "{clave}" | Palabra de busqueda: "{valor}"')
            
            palabra_busqueda_a_modificar = input('Dime la PALABRA DE BUSQUEDA que deseas modificar: ')
            
            palabra_normalizada = palabra_busqueda_a_modificar.lower()
            
            if palabra_normalizada in diccionario_busqueda:
                
                # Obtiene la CLAVE DEL DIRECTORIO ORIGINAL que tiene esa palabra
                clave_directorio_original = diccionario_busqueda[palabra_normalizada]
                
                palabra_modificada = input(f'Dime la nueva palabra de busqueda para la carpeta "{clave_directorio_original}": ')
                
                # Modifica el diccionario principal con la nueva palabra de busqueda
                DIRECTORIOS_Y_PALABRAS[clave_directorio_original] = palabra_modificada
                modifico_algo = True
                print(f"Palabra de busqueda de '{clave_directorio_original}' modificada a '{palabra_modificada}'.")
                
            else:
                print(f"Error: La palabra de busqueda '{palabra_busqueda_a_modificar}' no se encontro.")
        
        # Guarda la configuracion si se realizaron cambios
        if modifico_algo:
            guardar_configuracion(DIRECTORIOS_Y_PALABRAS)

    # El resto del codigo de organizacion continua IGUAL, pero ahora usa el diccionario actualizado DIRECTORIOS_Y_PALABRAS
        
    # 2. Crear el Directorio Principal
    ruta_principal = os.path.join(os.getcwd(), DIRECTORIO_PRINCIPAL)
    if not os.path.exists(ruta_principal):
        os.makedirs(ruta_principal)
        print(f"Creado directorio principal: {DIRECTORIO_PRINCIPAL}")

    # 3. Crear los Subdirectorios dentro del Principal
    rutas_subdirectorios = {}
    for subdirectorio in DIRECTORIOS_Y_PALABRAS:
        ruta_sub = os.path.join(ruta_principal, subdirectorio)
        if not os.path.exists(ruta_sub):
            os.makedirs(ruta_sub)
        rutas_subdirectorios[subdirectorio] = ruta_sub
        print(f"Creado subdirectorio: {subdirectorio}")

    # 4. Recorrer y mover los archivos
    archivos_movidos = 0
    archivos_no_movidos = 0

    # Recorre todos los elementos en el directorio actual
    for nombre_archivo in os.listdir(os.getcwd()):
        ruta_actual_archivo = os.path.join(os.getcwd(), nombre_archivo)
        
        # Ignorar directorios, el directorio principal creado y archivos ignorados
        if os.path.isdir(ruta_actual_archivo) or nombre_archivo == DIRECTORIO_PRINCIPAL or nombre_archivo == ARCHIVO_CONFIG:
            continue
            
        nombre, extension = os.path.splitext(nombre_archivo)
        if extension.lower() in EXTENSIONES_A_IGNORAR:
            continue

        movido = False
        
        # Iterar sobre las reglas de organizacion
        for nombre_sub, palabra_clave in DIRECTORIOS_Y_PALABRAS.items():
            
            # Comprobar si la palabra clave esta en el nombre del archivo (ignorando mayusculas/minusculas)
            if palabra_clave.lower() in nombre_archivo.lower():
                
                # Mover el archivo
                destino = os.path.join(rutas_subdirectorios[nombre_sub], nombre_archivo)
                shutil.move(ruta_actual_archivo, destino)
                print(f"➡️ '{nombre_archivo}' movido a '{nombre_sub}'")
                archivos_movidos += 1
                movido = True
                break  # Detener la busqueda, ya se movio

        if not movido:
            archivos_no_movidos += 1           

organizar_archivos()