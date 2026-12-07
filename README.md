# Sonic R 64 · Port no oficial para Nintendo 64

Sonic R 64 es un port no oficial desarrollado por Elihu Ontiveros. Adapta *Sonic R* a Nintendo 64 con Pyrite64, libdragon y Tiny3D. La versión de Saturn sirve como base para la presentación de los circuitos y la de PC como referencia para el comportamiento de carrera. El prototipo local permite jugar los cinco circuitos y requiere Expansion Pak de 8 MB.

## Capturas

Los cinco circuitos en Gopher64. Las imágenes muestran la salida desde el modo repetición en una compilación de pruebas del 6 de diciembre de 2026.

| Resort Island | Radical City |
| --- | --- |
| ![Sonic y sus rivales en la salida de Resort Island frente al agua y las montañas](docs/capturas/resort-island.png) | ![Tails y los demás corredores ante el túnel iluminado de Radical City](docs/capturas/radical-city.png) |
| **Regal Ruin** | **Reactive Factory** |
| ![Knuckles en la salida de Regal Ruin con las rampas y las pirámides al fondo](docs/capturas/regal-ruin.png) | ![Amy y los otros corredores en la parrilla de Reactive Factory](docs/capturas/reactive-factory.png) |
| **Radiant Emerald** | |
| ![Eggman y los otros corredores en la pista multicolor de Radiant Emerald](docs/capturas/radiant-emerald.png) | |

## Avances del proyecto

- **Menús y modos.** Selector de personaje, selector de circuito con miniaturas 3D giratorias, Grand Prix y cuatro variantes de Time Attack, incluidas las pruebas de globos y persecución.
- **Carrera y controles.** Control analógico de N64, balanceo en curvas, cámaras de salida y seguimiento, rivales que corren por carriles distintos y validación de vueltas al tomar rutas alternativas.
- **Mecánicas de pista.** Rampas, saltos con control en el aire, loopings, puertas que cobran anillos y coleccionables. Hay pruebas específicas para las pendientes pronunciadas y para recuperar el control al salir de un looping.
- **Presentación.** HUD con clasificación, parciales y minimapa, cuenta de salida, celebración, resultados con repetición, opciones de audio y guardado de ajustes cuando el cartucho ofrece EEPROM.
- **Renderizado.** Selección de filtro vecino o bilineal, alcance de dibujo ajustable, variantes de hora del día, reflejo de agua y efecto arcoíris en Radiant Emerald. El trabajo de rendimiento incluye agrupación por material, descarte por cámara y mediciones en N64 real.

## Estado y rendimiento por circuito

| Circuito | Avances destacados | Rendimiento observado |
| --- | --- | --- |
| **Resort Island** | Looping, puertas de anillos y ajustes de cámara cerca del puente. | **25,9 FPS** en Gopher64, vista fija en la parrilla con todo activo. |
| **Radical City** | Colisiones por capas, trampolines, puertas y seguimiento de los cuatro rivales en la primera bajada. | **25,2 FPS** en Gopher64, justo después de GO con cinco corredores y alcance CORTO. |
| **Regal Ruin** | Looping en ambos sentidos, seis superficies de lanzamiento verificadas y puertas de anillos. | **19,7 FPS** en Gopher64, al inicio de Grand Prix en una compilación de validación. |
| **Reactive Factory** | Bucle probado en ambos sentidos con Sonic y Amy, 46 conos con respuesta individual y recorte selectivo de suelo y adornos lejanos. | **25,24 FPS** en una vuelta de prueba en Gopher64 a 320×240. La variante de salida directa a 256×192 midió **21,60 FPS** en N64. |
| **Radiant Emerald** | Arcoíris animado y recuperación de movimiento en la subida al nivel superior. | **27,5 FPS** con arcoíris y **32,1 FPS** sin él, en una vista fija de Gopher64 con cinco corredores. |

Las cifras proceden de compilaciones y pruebas diferentes. Las vistas de la parrilla y las muestras al inicio describen solo ese encuadre. Las mediciones de vuelta completa publicadas aquí corresponden a Factory. El objetivo sigue siendo mantener 30 FPS durante la carrera, incluidos los tramos más pesados.

## Compilación local

**Estado actual.** La prerrelease pública y las dos copias originales todavía son insuficientes para compilar la ROM. Los pasos siguientes documentan el flujo de trabajo del proyecto privado, que incluye el código, las escenas y los recursos preparados.

El flujo de desarrollo usa Windows, PowerShell, Pyrite64 0.9.0 con libdragon y Tiny3D, MSYS2 y Python 3.12 con NumPy y Pillow. Los comandos de esta sección se ejecutan en la raíz del proyecto de desarrollo, donde están `project.p64proj`, los scripts y los recursos del port.

### Preparar las copias originales

Usa un BIN/CUE de Saturn de la edición USA/Brazil y la carpeta de datos de PC. Pasa la ruta al archivo CUE y a la carpeta de PC que contiene `BIN`, `AI`, `music` y `SOUND`.

```powershell
python .\tools\prepare_sources.py --saturn-cue 'D:\Juegos\Sonic R.cue' --pc-data 'D:\Juegos\Sonic R PC'
```

El script comprueba la pista de datos de Saturn y los archivos requeridos de PC. Extrae los archivos de Saturn en la caché local y registra la carpeta de PC que usará la conversión de audio.

### Compilar después de editar

```powershell
.\tools\build_global.ps1
```

El script comprueba el manifiesto y genera `Sonic_R_64.z64` en la raíz. Puedes indicar tu instalación con `-Editor`, `-Python` y `-MsysRoot`, o configurar `SONICR_PYRITE`, `SONICR_PYTHON` y `SONICR_MSYS_ROOT` como variables de entorno. El SDK de Pyrite64 debe estar instalado dentro de MSYS2. Ejecuta `.\tools\build_global.ps1 -Clean` para regenerar `build/` y `filesystem/`.

La ROM se puede probar en Gopher64 o en una Nintendo 64 con Expansion Pak de 8 MB. La preparación de entradas está automatizada. Para generar la ROM todavía se necesita el árbol local completo con las escenas editadas, los recursos convertidos y las referencias de PC que usa el port. Este repositorio público contiene la documentación, las capturas y el analizador de rendimiento.

## Qué puedes reproducir

El analizador incluido resume los datos de las vueltas de Reactive Factory y calcula el tiempo medio por cuadro, los FPS equivalentes y el porcentaje de cuadros que cumplen el presupuesto de 30 FPS. Requiere Python 3 y su biblioteca estándar.

```sh
python tools/summarize_benchmarks.py
```

El CSV contiene mediciones por vuelta. Las comparaciones conservan la ruta, cinco corredores y dos controles por experimento. El porcentaje dentro de presupuesto usa 33.333 microsegundos por cuadro. Los FPS equivalentes se obtienen del tiempo medio ponderado por número de cuadros.

## Comparaciones de vuelta completa en Factory

| Prueba | Plataforma | Referencia | Variante |
| --- | --- | ---: | ---: |
| Salida directa a 256×192 | N64 | 19,92 FPS | 21,60 FPS |
| Alcance de suelo estático de 34 m | Gopher64 | 24,60 FPS | 25,24 FPS |

La primera prueba mantuvo el mismo recorte de decorados en ambas resoluciones y dibujó directamente en tres buffers. La segunda mantuvo 320×240 y limitó el suelo estático bajo y opaco. Las colisiones se conservaron. La mejora de suelo sigue pendiente de medir en la consola y los resultados no alcanzan 30 FPS estables.

## Alcance del repositorio

Esta publicación contiene documentación, capturas, resultados y una herramienta autónoma para analizar las mediciones. Las copias de Saturn y PC, la ROM, los recursos extraídos, el código de terceros y los archivos de compilación quedan en el entorno de trabajo local.

Proyecto independiente sin afiliación con SEGA o Nintendo. Los nombres de los juegos y consolas se usan para identificar el proyecto y su plataforma.
