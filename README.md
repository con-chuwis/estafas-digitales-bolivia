# La red que se esconde detrás de las estafas digitales en Bolivia

Datos y cálculos del especial de [Con Chuwis](https://conchuwis.com) sobre las apps trampa que se anuncian en Bolivia, publicado en diciembre de 2026.

Abrimos una app que se anunciaba en Facebook con el nombre de Xuper TV, grabamos su instalación en un teléfono simulado y leímos su código. Aquí están las tablas que salieron de ese trabajo, las de los anuncios y páginas que la reparten, los relatos de las víctimas publicados en la prensa y las medidas que tomaron otros países.

## Antes de usar

- **Las direcciones están desactivadas** (`sitio[.]com`, `hxxps`). Son peligrosas. No las visites.
- **Las apps no se comparten.** `datos/muestras_apk.csv` trae sus huellas SHA-256, para reconocerlas.
- **No hay nombres de víctimas** ni de las personas que recibieron el dinero.
- **Leer un código no es ver un robo.** Las tablas dicen qué se vio (`visto`), qué está en el código (`leido`) y qué no se encontró (`no_hallado`).
- No está probado que esta app haya vaciado una cuenta en Bolivia.

## Qué hay

| Tabla | Qué es | Filas |
|---|---|---|
| [`anuncios.csv`](datos/anuncios.csv) | Anuncios activos en Bolivia con el nombre Xuper TV, uno por fila (16-dic-2026, 12:28) | 72 |
| [`anuncios_manana.csv`](datos/anuncios_manana.csv) | Conteo por página de la mañana del mismo día | 6 |
| [`dominios.csv`](datos/dominios.csv) | Direcciones de las páginas trampa, con su fecha de registro | 64 |
| [`muestras_apk.csv`](datos/muestras_apk.csv) | Huellas digitales de las apps analizadas | 6 |
| [`permisos.csv`](datos/permisos.csv) | Permisos que pide el programa, en palabras comunes | 59 |
| [`ordenes.csv`](datos/ordenes.csv) | Órdenes que el programa entiende a distancia | 56 |
| [`pantallas_falsas.csv`](datos/pantallas_falsas.csv) | Pantallas falsas que trae, con su texto y traducción | 29 |
| [`apps_vigiladas.csv`](datos/apps_vigiladas.csv) | Apps que el código nombra | 23 |
| [`pistas_autoria.csv`](datos/pistas_autoria.csv) | Pistas sobre quién hizo el programa, con su otra explicación posible | 19 |
| [`relato_y_codigo.csv`](datos/relato_y_codigo.csv) | Lo que contaron las víctimas frente a lo que hay en el código | 18 |
| [`casos_ola.csv`](datos/casos_ola.csv) | Relatos de cuentas vaciadas publicados en la prensa, sin nombres | 28 |
| [`casos_ola_ruta.csv`](datos/casos_ola_ruta.csv) | Transferencias y destinos de los mismos relatos | 28 |
| [`cronologia.csv`](datos/cronologia.csv) | Hechos de la ola en Bolivia | 24 |
| [`ia_evidencias.csv`](datos/ia_evidencias.csv) | Evidencia a favor y en contra de que la inteligencia artificial facilite estas apps | 30 |
| [`linea_kits.csv`](datos/linea_kits.csv) | Programas parecidos desde 2022 | 13 |
| [`incidentes_mundiales.csv`](datos/incidentes_mundiales.csv) | Grandes robos digitales, para comparar | 11 |
| [`terreno.csv`](datos/terreno.csv) | Indicadores de Bolivia y la región | 32 |
| [`medidas.csv`](datos/medidas.csv) | Ocho medidas, con su evidencia y lo que dejan pasar | 8 |
| [`normas.csv`](datos/normas.csv) | Normas bolivianas aplicables, con su texto | 33 |

El significado de cada columna está en [`datos/diccionario.csv`](datos/diccionario.csv). El nivel de una fuente es A (documento o dato primario, o evidencia propia), B (prensa o empresa que cita) o C (indicio).

## Rehacer los cálculos

Solo hace falta Python 3.10 o superior, sin instalar nada.

```bash
python3 analisis/cifras.py      # recalcula las cifras del especial y las compara con las publicadas
python3 pruebas/comprobar.py    # revisa tablas, direcciones desactivadas y diccionario
```

## Límites

- Los anuncios son los que mostró la Biblioteca de anuncios de Meta el 16 de diciembre de 2026 en nuestras búsquedas. No son el total.
- El conteo de la mañana (`anuncios_manana.csv`) es por página. No se guardó una fila por anuncio y usó otra búsqueda, así que no se puede comparar con el del mediodía.
- Las direcciones de la familia de Ratito comparten página, servidores o patrón. No está probado que sean de un mismo grupo, ni del mismo que Xuper TV.
- Los relatos son los que publicó la prensa. No son una muestra de las víctimas, y la suma de los montos es un piso.

## Licencia

Datos y textos, [CC BY 4.0](LICENSE-datos.md). Código, [MIT](LICENSE). Si encuentras un error, abre un *issue*.
