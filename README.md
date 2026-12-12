<p align="center">
  <a href="https://josoroma.github.io/anatomia-del-estado-costarricense/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="libro/img/portada-dark.svg">
      <img src="libro/img/portada-light.svg" alt="Portada de Anatomía del Estado costarricense: una torre de bloques apilados sobre una losa; el bloque superior, rojo, flota. Por Josoroma." width="340">
    </picture>
  </a>
</p>

<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="libro/img/logo-dark.svg">
    <img src="libro/img/logo-light.svg" alt="" width="44" align="center">
  </picture>
  Anatomía del Estado costarricense
</h1>

<p align="center"><strong>Cómo se financia, por qué crece y quién recibe qué.</strong></p>

<p align="center">
  <a href="https://josoroma.github.io/anatomia-del-estado-costarricense/"><strong>Leer el libro →</strong></a>
  ·
  <a href="libro/Anatomia-del-Estado-costarricense.md">Leerlo en Markdown</a>
</p>

<p align="center">
  por<br>
  <a href="https://github.com/josoroma">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="libro/img/josoroma-dark.svg">
      <img src="libro/img/josoroma-light.svg" alt="Josoroma" width="190">
    </picture>
  </a>
</p>

## De qué trata

En 2018 la Contraloría contó 260 incentivos salariales en 189 instituciones públicas. Solo 7 dependían de una evaluación.

Este libro sigue el dinero del Estado costarricense: de dónde sale, por qué el gasto crece sin que nadie lo decida cada año, qué entrega a cambio en educación, salud y pensiones, y quién recibe los beneficios que no dependen de ningún resultado. La tercera parte intenta responder cuáles son esos incentivos, en qué institución está cada uno, en qué partida del presupuesto se registran y quién los defiende.

Cada cifra lleva su año y su fuente enlazada. Donde un dato no pudo comprobarse, el texto lo dice.

18 capítulos · unas 8.800 palabras · 8 láminas animadas · más de 100 fuentes enlazadas

## Contenido

Prólogo: lo que se ve y lo que no se ve

Primera parte: el dinero

1. De dónde sale el dinero
2. Cuando no alcanza: la deuda
3. Por qué el gasto solo crece

Segunda parte: los servicios

4. Educación
5. Salud
6. Pensiones: el régimen general
7. Migración

Tercera parte: los 260 incentivos

8. El inventario
9. Las partidas
10. Institución por institución
11. Convenciones colectivas
12. Quién los defiende

Cuarta parte: los regímenes

13. Exoneraciones
14. Pensiones alternas
15. Solidaristas y fondos de ahorro
16. Mercados protegidos
17. Destinos fijos y planilla

Quinta parte: la mecánica

18. Cómo se crean y por qué duran

Al final, la nota sobre los hechos: qué se leyó directamente, qué viene de prensa y qué no se pudo confirmar.

## Láminas

<p align="center">
  <img src="libro/img/fig-03-rejilla.svg" alt="Una rejilla de 260 cubos; siete, rojos, se elevan." width="49%">
  <img src="libro/img/fig-05-pluses.svg" alt="Columnas de incentivos por cada 100 colones de salario base, por institución." width="49%">
</p>
<p align="center">
  <img src="libro/img/fig-02-presupuesto.svg" alt="El presupuesto 2027 como una columna de cuatro bloques." width="49%">
  <img src="libro/img/fig-07-capas.svg" alt="Dos pilas de pensiones; una tiene una tercera capa roja." width="49%">
</p>

## Límites

- El informe de la Contraloría que enumera los 260 incentivos (DFOE-PG-SGP-00001-2018) no pudo abrirse. El libro nombra más de cien conceptos por otras vías: el clasificador del gasto de Hacienda y las listas que publican algunas instituciones.
- La mayoría de las cifras oficiales se tomaron de prensa que cita a Hacienda, la Contraloría, la CCSS, la OCDE o el FMI.
- Varios inventarios son de 2017 a 2022 y llevan su año.

## Cómo se arma

No hay dependencias de compilación; basta Python 3.

```sh
python3 libro/herramientas/figuras.py   # dibuja la portada, la marca y las láminas en libro/img/
python3 libro/herramientas/sitio.py     # escribe index.html en la raíz
sh libro/herramientas/armar.sh          # une los capítulos en un solo Markdown
```

El texto vive en `libro/capitulos/`, un archivo por capítulo. La página sigue el tema Luma de shadcn, en claro y oscuro. El motor de dibujo isométrico es el mismo de [Traición Intelectual](https://github.com/josoroma/traicion-intelectual).

## Publicar en GitHub Pages

En el repositorio: Settings → Pages → Source: «Deploy from a branch», rama `main`, carpeta `/ (root)`. El archivo `.nojekyll` ya está incluido.
