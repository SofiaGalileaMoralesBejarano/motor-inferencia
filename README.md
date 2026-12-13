# Encadenamiento-adelante-atr-s-interfaz-de-voz-Insignia-MCP
### Sofia Galilea Morales Bejarano

### Insignia de curso Clude posteada en Linkedin:
## www.linkedin.com/in/sofia-galilea-morales-bejarano-954b10322
### Link del post: https://www.linkedin.com/in/sofia-galilea-morales-bejarano-954b10322/?trk=public-profile-join-page

# Motor de Inferencia - 3er Parcial Sistema de Compras


Proyecto para el 3er parcial donde se le agregaron encadenamiento hacia adelante, encadenamiento hacia atrás e interfaz de voz al motor de inferencia. El dominio que elegí es para decidir si salgo de compras y qué puedo comprar según mi presupuesto y promociones.

## Instalación

Necesitas Python 3.10 o superior e instalar estas librerías para el micrófono y la voz:

```bash
pip install SpeechRecognition pyttsx3 pyaudio
```

*(Nota: si `pyaudio` marca error al instalar en Windows, prueba con `pip install pipwin` y luego `pipwin install pyaudio`).*

## Ejecución

Abre la terminal en la carpeta del proyecto y corre:

```bash
python motor_inferencia.py
```

## Base de conocimiento

El programa arranca con estos hechos iniciales:
- `ya me pagaron`
- `es fin de semana`
- `hay descuentos`
- `necesito tenis`

Y estas son las reglas que evalúa el motor:
- **R1:** Si `ya me pagaron` -> `tengo dinero`
- **R2:** Si `tengo tarjeta` y `hay meses sin intereses` -> `tengo credito disponible`
- **R3:** Si `tengo dinero` y `es fin de semana` -> `voy a la plaza`
- **R4:** Si `voy a la plaza` y `hay descuentos` -> `voy de compras`
- **R5:** Si `voy de compras` y `necesito tenis` -> `compro tenis nuevos`
- **R6:** Si `voy de compras` y `tengo dinero` -> `compro ropa nueva`
- **R7:** Si `tengo credito disponible` y `es buen fin` -> `compro electronica`
- **R8:** Si `compro ropa nueva` y `hay promocion bancaria` -> `recibo cashback`

## Uso del programa

Al correrlo sale un menú en consola con las siguientes opciones:

1. **Encadenamiento hacia adelante:** Toma los hechos iniciales y empieza a disparar todas las reglas que se cumplan (`R1`, `R3`, `R4`, `R5`, `R6`), imprimiendo y leyendo en voz alta cada paso hasta llegar a las conclusiones.
2. **Encadenamiento hacia atrás (teclado):** Escribes una meta (por ejemplo `compro ropa nueva` o `compro electronica`) y el programa va hacia atrás revisando si se puede comprobar con los hechos actuales.
3. **Encadenamiento hacia atrás (voz):** Lo mismo que el anterior, pero le dictas la meta por el micrófono.
4. **Agregar hecho por voz:** Te permite dictar un hecho nuevo (como *"tengo tarjeta"* o *"es buen fin"*) para meterlo a la base de conocimientos y probar nuevas deducciones.
5. **Agregar hecho por teclado:** Para escribir el hecho nuevo manualmente si hay mucho ruido.
6. **Ver reglas:** Muestra en pantalla todas las reglas cargadas.
