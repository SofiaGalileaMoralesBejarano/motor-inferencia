import speech_recognition as sr
import pyttsx3

# --- CONFIGURACIÓN DE VOZ ---
engine = pyttsx3.init()
engine.setProperty('rate', 160)  # Velocidad de habla

def hablar(texto):
    print(f"[SISTEMA]: {texto}")
    engine.say(texto)
    engine.runAndWait()

def escuchar():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Escuchando... (habla claro)")
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=7)
            texto = r.recognize_google(audio, language="es-MX")
            print(f"[TÚ DIJISTE]: {texto}")
            return texto.lower().strip()
        except Exception:
            hablar("No te escuché bien, intenta de nuevo o escríbelo.")
            return ""

# --- BASE DE CONOCIMIENTO PROPIA: DOMINIO DE COMPRAS ---
# Formato: {"id": "R1", "si": ["condicion1", "condicion2"], "entonces": "conclusion"}
reglas = [
    {"id": "R1", "si": ["ya me pagaron"], "entonces": "tengo dinero"},
    {"id": "R2", "si": ["tengo tarjeta", "hay meses sin intereses"], "entonces": "tengo credito disponible"},
    {"id": "R3", "si": ["tengo dinero", "es fin de semana"], "entonces": "voy a la plaza"},
    {"id": "R4", "si": ["voy a la plaza", "hay descuentos"], "entonces": "voy de compras"},
    {"id": "R5", "si": ["voy de compras", "necesito tenis"], "entonces": "compro tenis nuevos"},
    {"id": "R6", "si": ["voy de compras", "tengo dinero"], "entonces": "compro ropa nueva"},
    {"id": "R7", "si": ["tengo credito disponible", "es buen fin"], "entonces": "compro electronica"},
    {"id": "R8", "si": ["compro ropa nueva", "hay promocion bancaria"], "entonces": "recibo cashback"}
]

# Hechos iniciales conocidos
hechos = [
    "ya me pagaron",
    "es fin de semana",
    "hay descuentos",
    "necesito tenis"
]

# --- 1. ENCADENAMIENTO HACIA ADELANTE ---
def encadenamiento_adelante():
    hablar("Iniciando encadenamiento hacia adelante para el sistema de compras.")
    base_hechos = list(hechos)
    reglas_usadas = []
    cambio = True

    print("\n--- TRAZA DE ENCADENAMIENTO HACIA ADELANTE ---")
    print(f"Hechos iniciales: {base_hechos}\n")

    while cambio:
        cambio = False
        for r in reglas:
            if r["id"] not in reglas_usadas:
                if all(condicion in base_hechos for condicion in r["si"]):
                    reglas_usadas.append(r["id"])
                    if r["entonces"] not in base_hechos:
                        base_hechos.append(r["entonces"])
                        mensaje = f"{r['id']} se dispara porque {' y '.join(r['si'])} es verdadero, entonces {r['entonces']} es verdadero."
                        hablar(mensaje)
                        cambio = True

    print(f"\nHechos finales deducidos: {base_hechos}")
    hablar("Deducción completada.")

# --- 2. ENCADENAMIENTO HACIA ATRÁS ---
def demostrar_meta(meta, nivel=0, visitados=None):
    if visitados is None:
        visitados = set()
        
    indent = "  " * nivel
    if meta in hechos:
        print(f"{indent}✔ '{meta}' ya es un hecho conocido (Verdadero).")
        return True

    if meta in visitados:
        return False
    visitados.add(meta)

    for r in reglas:
        if r["entonces"] == meta:
            print(f"{indent}🔍 Intentando demostrar '{meta}' usando {r['id']} (requiere: {r['si']})")
            if all(demostrar_meta(submeta, nivel + 1, visitados.copy()) for submeta in r["si"]):
                print(f"{indent}✅ {r['id']} comprobada -> '{meta}' es VERDADERO.")
                return True

    print(f"{indent}❌ No se pudo demostrar '{meta}'.")
    return False

def encadenamiento_atras(meta):
    if not meta:
        return
    hablar(f"Buscando demostrar la meta: {meta}")
    print(f"\n--- TRAZA DE ENCADENAMIENTO HACIA ATRÁS (META: {meta}) ---")
    resultado = demostrar_meta(meta)
    if resultado:
        hablar(f"Sí, se puede demostrar que {meta}.")
    else:
        hablar(f"No, no hay suficiente información para demostrar que {meta}.")

# --- 3. GESTIÓN DE HECHOS Y REGLAS ---
def agregar_hecho(nuevo_hecho):
    if nuevo_hecho and nuevo_hecho not in hechos:
        hechos.append(nuevo_hecho)
        hablar(f"Hecho agregado: {nuevo_hecho}")
    elif nuevo_hecho in hechos:
        hablar("Ese hecho ya estaba registrado.")

# --- MENÚ PRINCIPAL ---
def menu():
    hablar("Sistema experto de compras iniciado.")
    while True:
        print("\n==========================================")
        print("   SISTEMA EXPERTO DE DECISION DE COMPRAS")
        print("==========================================")
        print(f"Hechos actuales: {hechos}")
        print("------------------------------------------")
        print("1. Encadenamiento hacia ADELANTE (Deducir todo)")
        print("2. Encadenamiento hacia ATRÁS (Escribir meta)")
        print("3. Encadenamiento hacia ATRÁS por VOZ (Dictar meta)")
        print("4. Agregar un nuevo hecho por VOZ")
        print("5. Agregar un nuevo hecho por TECLADO")
        print("6. Ver base de reglas completa")
        print("0. Salir")
        
        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            encadenamiento_adelante()
        elif opcion == "2":
            meta = input("Escribe la meta a demostrar (ej. compro ropa nueva): ").lower().strip()
            encadenamiento_atras(meta)
        elif opcion == "3":
            hablar("Dime la meta que quieres comprobar.")
            meta_voz = escuchar()
            encadenamiento_atras(meta_voz)
        elif opcion == "4":
            hablar("Dime el nuevo hecho que deseas agregar.")
            hecho_voz = escuchar()
            agregar_hecho(hecho_voz)
        elif opcion == "5":
            hecho_txt = input("Escribe el nuevo hecho (ej. es buen fin): ").lower().strip()
            agregar_hecho(hecho_txt)
        elif opcion == "6":
            print("\n--- REGLAS DEL SISTEMA ---")
            for r in reglas:
                print(f"{r['id']}: SI {r['si']} ENTONCES '{r['entonces']}'")
        elif opcion == "0":
            hablar("Cerrando sistema experto. Hasta luego.")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()
