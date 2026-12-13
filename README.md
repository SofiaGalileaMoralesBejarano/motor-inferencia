# Encadenamiento-adelante-atr-s-interfaz-de-voz-Insignia-MCP
### Sofia Galilea Morales Bejarano

### Insignia de curso Clude posteada en Linkedin:
## www.linkedin.com/in/sofia-galilea-morales-bejarano-954b10322
### Link del post: https://www.linkedin.com/in/sofia-galilea-morales-bejarano-954b10322/?trk=public-profile-join-page

# Motor de Inferencia - 3er Parcial Sistema Experto de Compras

# Motor de Inferencia - 3er Parcial: Sistema Experto de Compras

Este proyecto extiende un motor de inferencia lógico agregando **encadenamiento hacia adelante**, **encadenamiento hacia atrás** e **interfaz de voz en español**, aplicado a un dominio de toma de decisiones de compras.

## Requisitos e Instalación
1. Tener instalado **Python 3.10 o superior**.
2. Instalar las librerías de reconocimiento y síntesis de voz:
```bash
pip install SpeechRecognition pyttsx3 pyaudio
```

## Cómo ejecutar
```bash
python motor_inferencia.py
```

## Base de Conocimiento (Dominio de Compras)
* **Hechos iniciales:** `ya me pagaron`, `es fin de semana`, `hay descuentos`, `necesito tenis`.
* **Reglas:**
  * **R1:** SI `ya me pagaron` ENTONCES `tengo dinero`
  * **R2:** SI `tengo tarjeta` Y `hay meses sin intereses` ENTONCES `tengo credito disponible`
  * **R3:** SI `tengo dinero` Y `es fin de semana` ENTONCES `voy a la plaza`
  * **R4:** SI `voy a la plaza` Y `hay descuentos` ENTONCES `voy de compras`
  * **R5:** SI `voy de compras` Y `necesito tenis` ENTONCES `compro tenis nuevos`
  * **R6:** SI `voy de compras` Y `tengo dinero` ENTONCES `compro ropa nueva`
  * **R7:** SI `tengo credito disponible` Y `es buen fin` ENTONCES `compro electronica`
  * **R8:** SI `compro ropa nueva` Y `hay promocion bancaria` ENTONCES `recibo cashback`

## Cómo usar las funcionalidades
1. **Encadenamiento hacia ADELANTE (Opción 1):** Deduce todo el conocimiento posible a partir de los hechos iniciales (`R1 -> R3 -> R4 -> R5 -> R6`), narrando en voz alta cada regla disparada.
2. **Encadenamiento hacia ATRÁS (Opciones 2 y 3):** Permite consultar si una meta es demostrable escribiéndola (Opción 2) o dictándola por micrófono (Opción 3), por ejemplo: *"compro ropa nueva"* o *"compro electronica"*.
3. **Interfaz de Voz y Gestión de Hechos (Opciones 3, 4 y 5):** Permite dictar metas o agregar nuevos hechos por micrófono (ej. *"es buen fin"*) para alterar las deducciones del sistema en tiempo real.
