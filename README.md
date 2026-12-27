# Ingeniería Industrial · Plan de Estudio 2027-1

Malla interactiva de requisitos entre cursos de Ingeniería Industrial (PUCP) en la Facultad
de Ciencias e Ingeniería (ciclos 5 al 10), actualizada al **plan 2027-1**, con dos rutas:
**ruta pregrado** y **ruta 5+1** (articulación con la Maestría en Ingeniería Industrial).

Creado por **Ing. Roberto Paz**.

**Ver la malla:** https://USUARIO.github.io/REPOSITORIO/
*(reemplaza `USUARIO` y `REPOSITORIO` una vez publicada — ver más abajo)*

![Vista previa de la malla](malla-plan-estudio-27-1-pregrado.png)

---

## Qué contiene

| Archivo | Qué es |
|---|---|
| `index.html` | Las mallas interactivas en **un solo archivo** (Facultad, con sus dos rutas): fuentes, logos e imágenes van incrustados, así que funciona sin conexión y sin dependencias. |
| `malla-plan-estudio-27-1-pregrado.png` | Malla de Facultad 2027-1, ruta pregrado, 6736 × 6308 px. |
| `malla-plan-estudio-27-1-ruta-5-1.png` | Malla de Facultad 2027-1, ruta 5+1, 6736 × 6308 px. |
| `malla-plan-estudio-26-2.png` | La malla anterior (plan 2026-2), como referencia histórica. |
| `generador/` | El código que produce todo, por si el plan cambia. |
| `generador/foto-roberto-paz.png` | La foto que sale en la ficha del autor; cámbiala ahí y vuelve a ejecutar `integrar.py`. |

## Cómo se usa

- **La cabecera azul es fija**: lleva el título y los logos arriba, y los
  controles abajo; no se mueve al desplazar el diagrama. Al pasar el cursor sobre
  **Ing. Roberto Paz** se abre su ficha con foto y especialidad.
- **Ruta pregrado / Ruta 5+1**: el conmutador de la barra cambia de ruta. La ruta
  pregrado cubre los bloques A, B, C y D con 1IND51, 2IND97, 2IND98 e IND328; la ruta 5+1 los
  cubre con 3IND56, IND604, IND606 e IND611 y usa los 4 obligatorios de maestría como electivos.
  Los cursos de bloque van en **amarillo con borde punteado** en las dos rutas, para mostrar
  que se pueden cambiar por su alternativa de pregrado o de posgrado, y cada uno lleva su
  etiqueta (*Bloque A · Decisiones*, etc.); su barra y su clave van en mostaza. Los electivos
  van en **azul claro**, con barra y rótulo en azul oscuro.
- **Cada curso va teñido con el color de su ciclo** (barra izquierda en el tono pleno y el
  resto del recuadro en un tono claro), para leer cada ciclo como un grupo.
- **Pasa el cursor sobre un curso** y el diagrama aísla sus dependencias: se resaltan los
  cursos que lo habilitan y los que dependen de él.
- **Zoom**: el botón flotante de la esquina inferior derecha tiene **+** y **−**. Al abrir,
  la malla encaja al ancho de la ventana.
- **Arrastra** con el mouse para desplazarte cuando estés con zoom.

## Cómo leer el diagrama

Cada flecha nace en el curso-requisito y apunta al curso que lo exige. El color indica el
tipo de relación, siguiendo la notación del plan de estudios:

| Color | Notación en el PDF | Significado |
|---|---|---|
| Azul | *(sin símbolo)* | Requiere el curso **aprobado** |
| Verde | `[ ]` | Aprobado **o** cursar en paralelo |
| Ámbar | `( )` | Haber cursado con nota 08 o más |
| Rojo | `{ }` | Haber cursado **o** cursar en paralelo |

Los requisitos que no son cursos de esos ciclos aparecen como
etiqueta dentro del recuadro: `1FIS04` es un curso aprobado de los ciclos 1 al 4, y
`70 cr. aprob.` son créditos acumulados del plan. Las claves con recuadro de color son
requisitos dibujados sin flecha.

---

## Publicar en GitHub Pages

1. Crea un repositorio **público** en GitHub y sube estos archivos (arrastrarlos a la web de GitHub basta).
2. Entra a **Settings → Pages**.
3. En *Source* elige **Deploy from a branch**, rama `main` y carpeta `/ (root)`. Guarda.
4. Espera un minuto. La URL aparece en esa misma página, con la forma
   `https://USUARIO.github.io/REPOSITORIO/`.

Cualquiera puede abrir ese enlace desde el navegador, sin cuenta de GitHub y sin instalar nada.
Cada vez que subas un `index.html` nuevo, el sitio se actualiza solo en un par de minutos.

> El repositorio debe ser público para que Pages funcione con una cuenta gratuita.
> Si lo necesitas privado, GitHub pide un plan de pago.

Después de publicar, actualiza el enlace del inicio de este README y la etiqueta
`og:image` de `index.html` con la URL completa del PNG, para que las vistas previas
al compartir el enlace muestren la malla.

---

## Regenerar las mallas

> **Plan 2027-1.** La malla de Facultad se genera ahora con `generador/malla2027.py`, que lee la
> ruta de la variable `RUTA` (`pre` o `51`) y el orden vertical fijado en `lay_pre.json` y
> `lay_51.json` (variable `LAYFIX`). Se parte del orden de la malla 2026-2 para que los cursos
> queden donde los alumnos ya los conocen. `integrar2027.py` toma el `index.html` anterior y
> reemplaza la malla de Facultad por las dos rutas; `exportar.py` saca los PNG.
> `check2027.py` da **0 cruces** en la ruta 5+1 y **2 cruces** en la ruta pregrado (los dos
> requisitos de 1IND49 y 1IND52 hacia 2IND97 y 2IND99), con **0 colisiones** en ambas.
>
> ```bash
> cd generador
> RUTA=pre LAYFIX=lay_pre.json python3 check2027.py
> RUTA=51  LAYFIX=lay_51.json  python3 check2027.py
> SRC=index_2026-2.html ALTOS='{"pre":3054,"51":3100}' python3 integrar2027.py ../index.html
> ALTOS2='{"stage":3154,"stage3":3154}' python3 ajustes.py ../index.html ../index.html   # solo Facultad, zoom flotante, colores y leyenda
> python3 exportar.py ../index.html
> ```
>
> Requisitos de 2IND97, 2IND98 y 2IND99: se usan los de los cursos que reemplazan (1IND53 e
> IND284) hasta que se publique el plan 2027-1 completo.

Solo necesitas Python 3 (sin librerías externas) y Playwright con un Chromium para exportar
los PNG. Para cambiar el plan, edita `COMUNES` y `RUTAS` al inicio de `malla2027.py`. Cada curso es
`(ciclo, clave, nombre, créditos, [requisitos])` y los requisitos se escriben tal como aparecen en
el PDF, con sus corchetes o paréntesis. Si agregas o quitas cursos, vuelve a calcular el orden
vertical con `python3 seedlay.py pre` (o `51`) y afínalo con `climb.py`.

`malla.py` y `check.py` son el generador del plan 2026-2 y quedan como referencia. En pantalla
cada malla se dibuja subida `SUBIDA` px para tapar la cabecera grande que lleva dentro; esa
cabecera solo reaparece al exportar los PNG, que es lo que hace `window.modoExport(true)`.

### Cómo se acomoda el diagrama

El orden vertical de los cursos no está escrito a mano: se calcula. El grafo se modela por capas
—una por ciclo— y las flechas que saltan más de un ciclo se parten en nodos ficticios, al estilo
Sugiyama. Sobre eso corren 80 barridos de baricentro y un refinamiento por transposición de pares,
lo que en el plan 2026-2 bajaba los cruces de 77 a 0.

El ruteo es ortogonal. Las anclas de cada recuadro no se reparten a ciegas: cada flecha **sale**
a la altura a la que va, dentro de lo que permite el orden y una separación mínima, de modo que
salen rectas cuando pueden y dos nunca arrancan a la misma altura; y un recuadro que recibe una
sola flecha la recibe **justo por la mitad**. Dentro de cada canal vertical los carriles se
ordenan con una búsqueda local (intercambios, reinserciones y 120 reinicios aleatorios) que
minimiza los cruces; a igualdad de cruces desempata la altura de salida, así que el destino más
alto se queda con el carril más a la izquierda y los cruces inevitables quedan como una X limpia
en vez de dos líneas que corren pegadas.

`check2027.py` reconstruye los trazados del SVG y comprueba la intersección segmento a segmento:
0 colisiones en las dos rutas, 0 cruces en la ruta 5+1 y 2 en la ruta pregrado.

---

Datos: Plan de Estudios de Ingeniería Industrial PUCP, Plan de Estudios Específico FCI 2026-2 y
comunicado «Ingeniería Industrial · Tu plan de estudios 2027-1».
Diseño y colores: **Made Easy**. Creador: **Ing. Roberto Paz**.
