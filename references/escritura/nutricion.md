# Reglas — Nutrición e hidratación

Parte de las reglas de escritura de `running-actualizar-sesion`. Qué lleva pauta, cómo se calcula y cómo se escribe, y el campo de carbohidratos por hora.
Son obligatorias en cualquier escritura del proyecto, la haga la skill que la haga.

## Nutrición e hidratación

Las cantidades salen de la "Referencia — Nutrición e hidratación en carrera"; los
productos, la tolerancia y la sudoración, de la nota Atleta. Esta sección solo fija cómo
se escriben.

**Qué lleva pauta**: lo que marca el apartado "Qué sesiones llevan pauta" de la referencia. Las sesiones de
carrera de 75 minutos o más (duración estimada por distancia y ritmo), las
carreras siempre, las sesiones a ritmo objetivo y simulacros que ensayan la
carrera A, y las de 45–75 minutos con calor (solo líquido). Las demás no llevan
nada sobre nutrición en el texto.

**Cálculo**: con el método del apartado "De la pauta a los productos" de la referencia. La cantidad por hora
nunca supera la tolerancia probada de la nota Atleta más un escalón. En la progresión
del intestino, el escalón sube solo si el atleta confirmó la sesión anterior sin
molestias. Las condiciones del día (previsión, si se conoce) ajustan líquido y
sodio.

**Texto** (en `description_raw`, en sesiones con pasos siempre junto a
`description`):

- Un párrafo propio que empieza por `Avituallamiento:`, justo antes de la línea de
  zapatillas (o al final, si no hay).
- Contenido, en prosa: qué producto y cuántas unidades, en qué minuto (en
  carreras, en qué kilómetro o avituallamiento), con cuánta agua, sales si
  aplican y, si la sesión es un escalón nuevo o un ensayo, una frase que lo diga.
  Si aporta, una frase sobre la comida previa o la recuperación.
- Productos por su nombre en la nota Atleta. Sin productos declarados, cantidades en
  gramos por toma.
- **Unidades con todas las letras**, como en todo texto libre: "25 gramos",
  "200 mililitros", "300 miligramos de sodio", "en el minuto 40". Nunca `g`,
  `ml`, `mg` ni `min`: `ml` y `m` se leen como pasos.
- Sin guiones ni listas: cualquier línea con guion llega al reloj como un paso.

Ejemplo:

```
Avituallamiento: un gel de [producto] en los minutos 35, 60 y 85, cada uno con unos 200 mililitros de agua. Es el primer día a 40 gramos por hora: si notas pesadez, la próxima vez se vuelve a 30. Sin calor previsto no hacen falta sales.
```

**Campo `carbs_per_hour`**: en toda sesión o carrera con pauta, el objetivo en
gramos por hora, entero, de lo que se toma durante la sesión o la carrera: el
gel previo a la salida no cuenta. Si una sesión deja de tener pauta, se pone a 0. Se envía
**en una llamada sin `description` ni `description_raw`**: junto a
`duration_seconds` en la segunda llamada, o en una propia. Se verifica después
(ver "Verificación"); si al enviarlo junto a la duración alguno de los dos no se
graba, se envían por separado.

**Carreras**: el punto 4 del contenido de su descripción sigue este mismo
criterio, en prosa dentro de la descripción y sin la etiqueta
`Avituallamiento:` si encaja mejor en el texto. Una carrera que no necesita gel lo
dice ("Sin gel: con un buen desayuno basta").
