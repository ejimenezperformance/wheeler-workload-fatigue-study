# Wheeler Workload & Fatigue Study — De "Qué Pasó" a "Qué Podría Implicar"

**Fase 2 del caso de estudio de Wheeler: ¿su rediseño de arm angle
también implica un cambio en la carga estimada de codo? ¿Y hay una firma
detectable de fatiga dentro de temporada a través de seis años de datos
pitch-level?**

Parte del portafolio analítico de [Emerson Performance](https://github.com/ejimenezperformance)
(framework EP-TSP). Extiende
[wheeler-dri-case-study](https://github.com/ejimenezperformance/wheeler-dri-case-study)
(que estableció el rediseño mecánico y sus implicaciones de rendimiento)
hacia preguntas de riesgo de lesión y fatiga, usando el mismo dataset
pitch-level subyacente.

*[English version available here](README.md)*

---

## La pregunta

`wheeler-dri-case-study` estableció que la caída de arm angle de Wheeler
(38.8° → 22.1°, four-seam) fue un rediseño controlado, no un declive —
su consistencia de release se mantuvo y su velocidad no colapsó. Este
proyecto hace dos preguntas de seguimiento que pasan de descriptivo a
predictivo: ¿ese rediseño tiene implicaciones para la carga de codo
(informado por literatura biomecánica), y hay alguna evidencia de fatiga
acumulándose dentro de una temporada que este framework debería
considerar?

## Hallazgo 1 — El rediseño bajó la carga estimada de codo, no solo el ángulo

![Tendencia de proxy de torque](outputs/torque_proxy_trend_ES.png)

| Temporada | Arm Angle | Volumen de Pitcheos | Cambio Est. de Torque (Nm, vs. 2020) |
|---|---|---|---|
| 2020 | 37.9° | 1,239 | 0.0 (línea base) |
| 2022 | 34.8° | 2,846 | -1.3 |
| 2024 | 24.6° | 3,450 | -5.6 |
| 2026 | 22.2° | 1,614 | -6.6 |

Usando un proxy basado en literatura (Driveline Baseball, 2026: el
torque en varo de codo aumenta aproximadamente 4.23 Nm por cada 10° de
aumento en arm angle), el rediseño mecánico de Wheeler está asociado con
una **reducción estimada de 6.6 Nm** en torque en varo de codo de 2020 a
2026 — junto con rendimiento sostenido (establecido en el caso de
estudio original). Esto replantea el hallazgo original: el rediseño no
fue solo neutral en rendimiento, pudo haber reducido riesgo, según esta
relación específica de literatura. **Este es un cálculo proxy, no una
medición biomecánica directa** — ver Limitaciones.

## Hallazgo 2 — Sin firma consistente de fatiga dentro de temporada

![Fatiga dentro de temporada](outputs/within_season_fatigue_ES.png)

La velocidad mensual, expresada como desviación del propio promedio de
cada temporada, no muestra un patrón repetido de caída tardía a través
de seis años. Algunas temporadas (2022, 2024) muestran velocidad
*subiendo* hacia septiembre/octubre; otras (2020, 2025) muestran caídas
a mitad de temporada que no persisten. No hay evidencia en este dataset
de una firma sistemática de fatiga ligada al tiempo calendario dentro de
una temporada para este pitcher.

## Por qué esto importa

Juntos, estos hallazgos refinan — pero no contradicen — la conclusión
del caso de estudio original. El rediseño mecánico parece haber reducido
el estrés estimado de codo además de mantener rendimiento, lo cual
fortalece la narrativa de "rediseño controlado". Por separado, la
ausencia de una firma de fatiga dentro de temporada sugiere que
cualquier cambio que Wheeler haya hecho en su mecánica no ha venido a
costa de un declive detectable de durabilidad dentro de temporada —
aunque esto no dice nada sobre manejo de carga a través de una carrera
completa o riesgo de lesión a largo plazo, lo cual requeriría monitoreo
biomecánico real, no proxies de datos públicos.

## Estructura del repo

```
wheeler-workload-fatigue-study/
├── data/
│   └── wheeler_release_data.csv
├── scripts/
│   ├── workload_fatigue_analysis.py
│   └── ep_chart_style.py
└── outputs/
    ├── torque_proxy_trend_{EN,ES}.png
    ├── within_season_fatigue_{EN,ES}.png
    └── season_summary_torque_proxy.csv
```

## Reproducir el análisis

```bash
git clone https://github.com/ejimenezperformance/wheeler-workload-fatigue-study.git
cd wheeler-workload-fatigue-study
pip install pandas matplotlib numpy
python scripts/workload_fatigue_analysis.py
```

## Metodología

- **Fuente de datos:** el mismo dataset pitch-level de Statcast que
  `wheeler-dri-case-study` (19,021 pitcheos, 2020-2026): fecha de
  juego, tipo de pitcheo, velocidad de release, posición de release,
  arm angle.
- **Proxy de torque:** `(arm_angle - ángulo_línea_base_2020) / 10 * 4.23
  Nm`, aplicado por pitcheo y promediado por temporada. La relación de
  4.23 Nm/10° se cita de reportes de Driveline Baseball (2026) sobre
  torque en varo de codo y arm angle.
- **Fatiga dentro de temporada:** velocidad media mensual menos la media
  general de esa misma temporada, graficada por mes a través de las seis
  temporadas. Se excluyeron meses con menos de 20 pitcheos para evitar
  ruido de muestra pequeña (ej. apariciones parciales en marzo/noviembre).

## Limitaciones

- **El proxy de torque no es una medición biomecánica.** Es una
  extrapolación lineal de una relación de literatura citada (arm angle →
  torque) aplicada a datos de posición de release de Statcast. No
  considera velocidad, carga de trabajo, mezcla de tipos de pitcheo, o
  anatomía individual — todo lo cual afecta la carga real de codo. Trata
  las cifras en Nm como ilustrativas, no clínicas.
- **Un solo pitcher, seis temporadas.** Esto no es un estudio
  poblacional; los hallazgos aquí describen a Wheeler específicamente y
  no deberían generalizarse a otros pitchers sin validación
  independiente (ver `league-arm-angle-study` para el análisis de arm
  angle a nivel liga que este portafolio ya completó).
- **La ausencia de una firma de fatiga en estos datos no descarta la
  fatiga.** Significa que la velocidad sola, agregada mensualmente, no
  muestra una para este pitcher a través de estas temporadas — la fatiga
  real podría aún aparecer en métricas no analizadas aquí (decaimiento
  de spin rate, deriva del punto de release dentro de una sola salida,
  etc.).
- **El historial de salud/lesiones no está incorporado.** Este análisis
  usa solo datos públicamente disponibles de tracking de pitcheos, no
  registros médicos, bitácoras de entrenamiento, o historial de lista de
  lesionados, que serían necesarios para cualquier evaluación real de
  riesgo de lesión.

## Contacto

**Emerson Jiménez** — Strength & Conditioning Coach, Baseball Performance
Specialist. [Emerson Performance](https://github.com/ejimenezperformance) ·
[@emersonperformance](https://instagram.com/emersonperformance)

---

*Framework EP-TSP y diseño © Emerson Performance. Datos de Statcast/
Baseball Savant son de dominio público, uso no comercial.*
