# Handoff Guide (para el próximo estudiante)

Este documento complementa el `README.md`. Su propósito es que otra persona pueda **entender la estructura**,
**saber qué hace cada script/módulo**, y **correr el análisis sin fricción** (sin notebooks).

---

## 1) Idea central del proyecto

Este repositorio implementa un *baseline reproducible* para el espectro JWST/NIRSpec de NGC 1333–SVS3 en formato IPAC (`.tbl`):

- Leer el archivo `.tbl`
- Filtrar datos de buena calidad (`FLAGS == 0`)
- Ordenar por longitud de onda
- Exportar una tabla limpia (ECSV) para trabajo posterior
- Graficar el espectro completo (1–5 µm) y guardar figuras

**Deliberadamente NO hace** identificación automática de líneas ni sustracción científica del continuo.
Eso se deja para extensiones futuras (ver Sección 6).

---

## 2) ¿Por qué esto es “un paquete” de Python?

El repositorio tiene dos “capas”:

1) **Paquete importable (reusable):**
   - Está en `src/ngc1333_svs3_pdr/`
   - Permite hacer imports del tipo:
     ```python
     from ngc1333_svs3_pdr.io import read_ipac_table
     ```

2) **Scripts ejecutables (entry points):**
   - Están en `scripts/`
   - Son los que se corren desde consola para generar resultados.

### ¿Por qué el directorio del paquete se llama igual que el paquete?
Porque en Python el nombre del paquete viene del **nombre del folder** que contiene `__init__.py`.
Aquí ese folder es:

```
src/ngc1333_svs3_pdr/
```

El “nombre del proyecto” puede ser distinto (por ejemplo el repo en GitHub),
pero el **nombre del paquete** (lo que importas en Python) es `ngc1333_svs3_pdr`.

---

## 3) Función de cada directorio

### `data/`
Contiene datos de entrada. En este proyecto solo usamos `raw/`.

- `data/raw/boersma_2023/`
  - Contiene el archivo IPAC `.tbl` original.
  - **Regla:** no modificarlo. Si quieres una versión limpia, exporta a `outputs/tables/`.

### `src/`
Código *reusable* (módulos). Es la “biblioteca” del proyecto.

### `scripts/`
Código “ejecutable” (tareas concretas). Piensa en esto como “botones” en línea de comando.

### `outputs/`
Resultados generados automáticamente. Seguro borrarlo y regenerar.

- `outputs/figures/` : imágenes (PNG/PDF)
- `outputs/tables/`  : tablas derivadas (ECSV, etc.)
- `outputs/logs/`    : logs (si se añade logging en el futuro)
- `outputs/reports/` : notas/mini-reportes generados por scripts (futuro)

### `docs/`
Documentación humana (metodología, diccionario de datos, esta guía).

---

## 4) Qué hace cada archivo de código

### Scripts (se ejecutan)
- `scripts/plot_spectrum.py`
  - Pipeline actual:
    1. lee `.tbl`
    2. filtra `FLAGS==0`
    3. ordena por `WAVELENGTH`
    4. exporta tabla limpia a ECSV
    5. grafica el espectro completo (PNG + PDF)

- `scripts/run_all.py`
  - Por ahora llama a `plot_spectrum.py`.
  - Es un “wrapper” para que el flujo crezca sin romper comandos existentes.

### Módulos del paquete (se importan)
- `src/ngc1333_svs3_pdr/io.py`
  - lectura del IPAC table
  - creación de carpetas de salida

- `src/ngc1333_svs3_pdr/cleaning.py`
  - filtrado por `FLAGS`
  - ordenamiento por longitud de onda

- `src/ngc1333_svs3_pdr/spectrum.py`
  - convierte `Table` → `Spectrum1D` con unidades

- `src/ngc1333_svs3_pdr/plotting.py`
  - funciones de plotting consistentes y guardado de figuras

- `src/ngc1333_svs3_pdr/continuum.py`
  - utilidades simples (p.ej. running median) para estimar continuo
  - **no se usa por defecto** en el baseline actual

- `src/ngc1333_svs3_pdr/config.py`
  - constantes/valores por defecto (nombres de outputs, labels, etc.)

---

## 5) Cómo correr el análisis (con conda)

Desde la raíz del repo:

1) Crear y activar el environment:
```bash
conda env create -f environment.yml
conda activate ngc1333-svs3-pdr
```

2) (Recomendado) instalar el paquete en modo editable:
```bash
pip install -e .
```

3) Correr el análisis:
```bash
python scripts/plot_spectrum.py   --tbl data/raw/boersma_2023/NGC1333-SVS3_full_1_nirspec_spliced.tbl   --outdir outputs
```

---

## 6) Cómo extender sin romper la estructura (futuro)

### A) Sustracción de continuo
- Crear un módulo nuevo, por ejemplo:
  - `src/ngc1333_svs3_pdr/continuum_removal.py`
- Crear un script nuevo, por ejemplo:
  - `scripts/remove_continuum.py`
- Guardar outputs en:
  - `outputs/tables/` y `outputs/figures/`

### B) Identificación de líneas
- Crear un módulo nuevo, por ejemplo:
  - `src/ngc1333_svs3_pdr/line_identification.py`
- Crear un script nuevo, por ejemplo:
  - `scripts/analyze_lines.py`
- Mantener el pipeline original intacto para reproducibilidad.

---

## 7) Qué revisar si algo falla

- ¿Activaste el environment correcto? (`conda info --envs`)
- ¿Existe el `.tbl` en la ruta que pasaste?
- ¿El archivo trae columnas `WAVELENGTH`, `FLUX`, `FLAGS`?
- Si el plot sale vacío, verifica:
  - unidades / rangos
  - si el filtrado por FLAGS dejó 0 filas (raro, pero posible si FLAGS no es 0/1)

---

## 8) Filosofía del repositorio

- Baseline simple, limpio y reproducible primero
- Extensiones científicas después, en módulos/scripts nuevos
- Sin notebooks para facilitar HPC y trazabilidad
