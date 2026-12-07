# Sonic R 64 · Port no oficial para Nintendo 64

Sonic R 64 es un proyecto de fans que explora la adaptación de *Sonic R* a Nintendo 64 tomando como referencia las versiones de Saturn y PC. Este repositorio documenta el trabajo de optimización del renderizador, cámara y colisiones, con mediciones en emulador y consola.

## Qué puedes reproducir

El analizador incluido resume los datos de las vueltas de Reactive Factory y calcula el tiempo medio por cuadro, los FPS equivalentes y el porcentaje de cuadros que cumplen el presupuesto de 30 FPS. Requiere Python 3 y su biblioteca estándar.

```sh
python tools/summarize_benchmarks.py
```

El CSV contiene mediciones por vuelta. Las comparaciones conservan la ruta, cinco corredores y dos controles por experimento. El porcentaje dentro de presupuesto usa 33.333 microsegundos por cuadro. Los FPS equivalentes se obtienen del tiempo medio ponderado por número de cuadros.

## Resultados de Factory

| Prueba | Plataforma | Referencia | Variante |
| --- | --- | ---: | ---: |
| Salida directa a 256×192 | N64 | 19,92 FPS | 21,60 FPS |
| Alcance de suelo estático de 34 m | Gopher64 | 24,60 FPS | 25,24 FPS |

La primera prueba mantuvo el mismo recorte de decorados en ambas resoluciones y dibujó directamente en tres buffers. La segunda mantuvo 320×240 y limitó el suelo estático bajo y opaco. Las colisiones se conservaron. La mejora de suelo sigue pendiente de medir en la consola y los resultados no alcanzan 30 FPS estables.

## Alcance del repositorio

Esta publicación contiene documentación, resultados y una herramienta autónoma para analizar las mediciones. Las copias de Saturn y PC, la ROM, los recursos extraídos, el código de terceros y los archivos de compilación quedan en el entorno de trabajo local.

Proyecto independiente de fans sin afiliación con SEGA o Nintendo. Los nombres de los juegos y consolas se usan para identificar el proyecto y su plataforma.
