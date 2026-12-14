# Plantilla: Informe de Cierre Financiero Anual

Copiar el bloque de abajo a `reports/annual-close/<AAAA>/cierre-financiero-anual-<AAAA>.md` y completar. No editar esta plantilla en el lugar.

~~~markdown
---
report_type: annual_financial_close
fiscal_year: <AAAA>
cutoff_date: <AAAA>-12-31
status: preliminar | definitivo | reexpresado
generated_at: <ISO-8601 America/Santiago>
correlation_id: <uuid>
client_profile_version: <int>
snapshot_sha256: <hash | pendiente>
evidence_count: <n>
presentation_currencies: [CLP, USD]
usd_clp_observed_cutoff: <valor y fecha>
usd_clp_observed_prior: <valor y fecha>
language: es-CL
---

# Cierre Financiero Anual <AAAA> — Hogar

**Período:** 01-01-<AAAA> a 31-12-<AAAA> · **Corte:** 31-12-<AAAA> · **Estado:** <preliminar/definitivo>
**Leyenda:** [D] documentado · [C] calculado · [E] estimado · [F] faltante

## Supuestos y parámetros de cierre

| Parámetro | 31-12-<AAAA> | 31-12-<AAAA-1> | Fuente |
|---|---|---|---|
| Dólar observado (CLP por USD) | | | |
| UF (CLP) | | | |
| EUR (CLP) | | | |
| UTM (CLP) | | | |
| IPC anual (%) | | | |

- **Presentación:** doble, en CLP y en USD al dólar observado del corte. La UF solo valoriza instrumentos en UF y alimenta la línea "Efecto UF"; no es columna de presentación.
- **Conversión a USD:** saldos al dólar observado de cada fecha de cierre; flujos del año al dólar observado promedio mensual.
- **Consolidación:** hogar completo (ambos cónyuges). Las empresas relacionadas se informan solo en la nota 5.8 y no forman parte del patrimonio neto.
- **Criterio por defecto:** los aportes previsionales obligatorios cuentan como **ahorro** (aumentan un activo), no como gasto.
- **Otros supuestos:** <método de valorización de activos reales, tolerancia de conciliación, base comparativa (cierre formal o reconstrucción)>.

## 0. Resumen Ejecutivo y KPIs

<3–5 líneas: resultado del año, cambio patrimonial y principales causas.>

| KPI | <AAAA> CLP | <AAAA> USD | <AAAA-1> CLP | <AAAA-1> USD | Variación (%) |
|---|---|---|---|---|---|
| Patrimonio neto al 31-12 | | | | | |
| Ingresos totales del año | | | | | |
| Gastos totales del año | | | | | |
| Ahorro neto del año (incl. aportes previsionales) | | | | | |
| Tasa de ahorro (%) | | | | | |
| Rentabilidad de inversiones (nominal y real) | | | | | |
| Liquidez (meses de gasto cubiertos) | | | | | |
| Endeudamiento (pasivos / activos, %) | | | | | |
| Carga financiera (servicio de deuda / ingresos, %) | | | | | |

## 1. Balance General al 31-12

| Cuenta | Moneda origen | Monto origen | CLP <AAAA> | USD <AAAA> | CLP <AAAA-1> | USD <AAAA-1> | Etiqueta |
|---|---|---|---|---|---|---|---|
| **Activos líquidos** | | | | | | | |
| Cuentas bancarias y billeteras | | | | | | | |
| Depósitos a plazo (incl. interés devengado) | | | | | | | |
| **Inversiones** | | | | | | | |
| Corretaje / fondos / acciones locales | | | | | | | |
| Corretaje / acciones en el exterior | | | | | | | |
| Acciones del empleador | | | | | | | |
| Criptoactivos | | | | | | | |
| **Previsión** | | | | | | | |
| AFP obligatoria (por titular) | | | | | | | |
| APV (por régimen y titular) | | | | | | | |
| **Activos reales y otros** | | | | | | | |
| Vivienda principal | | | | | | | |
| Otros inmuebles | | | | | | | |
| Vehículos | | | | | | | |
| Préstamos por cobrar | | | | | | | |
| **Total activos** | | | | | | | |
| **Pasivos** | | | | | | | |
| Hipoteca (saldo insoluto) | | | | | | | |
| Préstamos personales / de empleador | | | | | | | |
| Tarjetas de crédito por pagar | | | | | | | |
| Otras deudas | | | | | | | |
| **Total pasivos** | | | | | | | |
| **Patrimonio neto** | | | | | | | |

> Las partidas en UF se valorizan con la UF del 31-12 y luego se presentan en CLP y USD.
> Memo: participación en empresas relacionadas — ver nota 5.8 (no incluida en el patrimonio neto).

## 2. Estado de Resultados (01-01 a 31-12)

| Concepto | CLP | USD | % de ingresos | Presupuesto (CLP) | Desviación (CLP) | Etiqueta |
|---|---|---|---|---|---|---|
| **Ingresos ordinarios** | | | | | | |
| Remuneraciones líquidas (por titular) | | | | | | |
| Arriendos y otros ingresos recurrentes | | | | | | |
| **Ingresos extraordinarios** | | | | | | |
| Bonos, devoluciones de impuestos, otros | | | | | | |
| **Total ingresos** | | | | | | |
| **Gastos de consumo** | | | | | | |
| Vivienda y servicios | | | | | | |
| Alimentación y hogar | | | | | | |
| Transporte | | | | | | |
| Salud y seguros | | | | | | |
| Educación / familia / otros | | | | | | |
| **Costos financieros** | | | | | | |
| Intereses de deudas; comisiones | | | | | | |
| **Total gastos** | | | | | | |
| **Ahorro neto del año** | | | | | | |

> La amortización de capital y los aportes a ahorro/inversión no son gasto; se muestran en el Flujo de Efectivo.
> Aportes previsionales obligatorios: tratados como ahorro (criterio por defecto declarado en los supuestos).

## 3. Estado de Flujo de Efectivo

| Flujo | CLP | USD | Etiqueta |
|---|---|---|---|
| **Operación** | | | |
| Ingresos cobrados | | | |
| Gastos pagados | | | |
| Intereses y dividendos cobrados | | | |
| *Flujo neto de operación* | | | |
| **Inversión** | | | |
| Aportes a depósitos, fondos, corretaje, APV | | | |
| Rescates / vencimientos / ventas | | | |
| Compra / venta de activos reales | | | |
| *Flujo neto de inversión* | | | |
| **Financiamiento** | | | |
| Préstamos recibidos | | | |
| Amortización de capital (hipoteca y préstamos) | | | |
| *Flujo neto de financiamiento* | | | |
| **Variación neta de efectivo** | | | |
| Efectivo al 01-01 | | | |
| Efectivo al 31-12 | | | |

> Cuadre: efectivo inicial + variación neta = efectivo final. Cualquier diferencia por conversión a USD se informa aparte.

## 4. Estado de Cambios en el Patrimonio

| Componente | CLP | USD | Etiqueta |
|---|---|---|---|
| Patrimonio neto al 31-12-<AAAA-1> | | | |
| (+) Ahorro neto del año (incl. aportes previsionales) | | | |
| (+) Rentabilidad de inversiones (realizada y no realizada, en moneda de origen) | | | |
| (+/−) Efecto UF (reajuste de activos y pasivos en UF) | | | |
| (+/−) Efecto tipo de cambio (activos y pasivos en moneda extranjera; en USD incluye la conversión de partidas en CLP) | | | |
| (+/−) Revalorización de activos reales | | | |
| (+/−) Otros (herencias, aportes/retiros extraordinarios, correcciones) | | | |
| **Patrimonio neto al 31-12-<AAAA>** | | | |

> Cuadre: patrimonio inicial + componentes = patrimonio final (Balance). Diferencias no explicadas se informan como "no conciliado".

## 5. Notas y Anexos

### 5.1 Rentabilidad por cartera e instrumento

| Cartera / instrumento | Valor inicial | Aportes netos | Valor final | Rentab. nominal | Rentab. real | Moneda origen | Etiqueta |
|---|---|---|---|---|---|---|---|

### 5.2 Calendario de vencimientos y deudas vigentes

| Instrumento / deuda | Titular | Moneda | Monto | Vencimiento | Tipo (fijo/renovable) | Decisión pendiente |
|---|---|---|---|---|---|---|

### 5.3 Seguros y coberturas al cierre

| Póliza (tipo) | Asegurado | Vigencia | Prima anual | Cobertura / deducible | Observación |
|---|---|---|---|---|---|

### 5.4 Resumen tributario preparatorio (Operación Renta <AAAA+1>)

| Concepto | Monto (CLP) | Certificado / fuente | Observación |
|---|---|---|---|
| Rentas del trabajo y retenciones | | | |
| APV por régimen (A/B) | | | |
| Intereses, dividendos y ganancias de capital locales | | | |
| Rentas y retenciones del exterior | | | |
| Otras rentas | | | |

> Informativo: no reemplaza la declaración ni la asesoría tributaria.

### 5.5 Brechas, supuestos y estimaciones

| Ítem | Tipo ([E]/[F]) | Método o motivo | Impacto estimado | Acción requerida |
|---|---|---|---|---|

### 5.6 Fuentes documentales

| Documento | Período | Evidencia (sha256 abreviado) |
|---|---|---|

### 5.7 Control de congelamiento

- Snapshot del perfil: `<archivo>` · sha256 `<hash>`
- Manifest: `manifest.sha256` · Fecha de congelamiento: `<fecha>` · Aprobado por el usuario: `<sí/no>`
- Reexpresiones: `<ninguna | -r1 con motivo>`

### 5.8 Empresas relacionadas (solo informativo, fuera del patrimonio neto)

| Empresa | Participación | Fecha y fuente del dato | Valor patrimonial informado (CLP) | Observación |
|---|---|---|---|---|
~~~
