# ElectroSim Pro ⚡

Aplicación educativa para análisis de un circuito resistivo DC y visualización de conceptos de cálculo multivariable.

## Funcionalidades
- Ley de Ohm, potencia, caída de tensión y pérdidas Joule.
- Controles interactivos para modificar parámetros.
- Integral doble numérica de f(x,y)=x+y en regiones rectangulares.
- Gradiente de f(x,y)=x²+y².
- Curva V-I, superficie 3D, curvas de nivel y campo vectorial.
- Exportación de resultados a CSV y una gráfica PNG.

## Requisitos
Python 3.10 o superior recomendado.

## Instalación en Windows
1. Instala Python y Visual Studio Code.
2. Abre esta carpeta en VS Code.
3. Abre Terminal > New Terminal.
4. Ejecuta:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

La aplicación se abrirá normalmente en `http://localhost:8501`.

## Estructura
- `app.py`: interfaz y navegación.
- `modules/`: funciones de cálculo, gráficas y exportación.
- `data/`: datos de ejemplo.
- `docs/`: metodología y manual.
- `assets/`: recursos gráficos.
- `exports/`: reservado para archivos locales exportados.

## Modelo y alcance
El módulo eléctrico representa un circuito resistivo ideal de corriente directa. La corriente se calcula como I = (V/R) × factor de carga. La potencia de entrada al elemento resistivo se calcula como P = V × I y las pérdidas resistivas como I²R. El modelo es educativo y no sustituye cálculos de ingeniería certificados ni mediciones reales.

Las herramientas de cálculo multivariable utilizan funciones de ejemplo especificadas en la interfaz. Los resultados deben interpretarse dentro de ese alcance.

## Validación rápida
- En la integral doble con límites x,y de 0 a 1, el resultado esperado para f(x,y)=x+y es 1.
- Para f(x,y)=x²+y² en (2,3), el gradiente es (4,6) y su magnitud es √52.

## Licencia
MIT. Consulta `LICENSE`.
