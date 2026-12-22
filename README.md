\# REE - Sistema de predicción de demanda eléctrica



Proyecto desarrollado por el Grupo A para la asignatura

de Ingeniería de Software del Grado en Inteligencia Artificial.



\## Descripción



El proyecto tiene como objetivo desarrollar una aplicación

que permita analizar, visualizar y predecir la demanda

eléctrica mediante modelos de aprendizaje automático.



\## Funcionalidades previstas



\- Carga y validación de archivos CSV.

\- Preparación y tratamiento de datos.

\- Predicción mediante regresión lineal.

\- Evaluación de modelos predictivos.

\- Guardado y carga de modelos.

\- Visualización gráfica de la demanda eléctrica.



\## Estructura del repositorio



\- `src/`: código fuente de la aplicación.

\- `tests/`: pruebas del software.

\- `docs/`: documentación técnica.

\- `.github/workflows/`: flujos de integración continua.

\- `requirements.txt`: dependencias del proyecto.



\## Instalación



Clonar el repositorio:



```bash

git clone https://github.com/olallaap/REE-Grupo-A.git

cd REE-Grupo-A

```



Crear un entorno virtual e instalar las dependencias:



```bash

python -m venv .venv

```



En Windows:



```powershell

.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt

```
## Integración continua

El proyecto utiliza GitHub Actions para ejecutar automáticamente
las pruebas del software mediante Pytest.

Los workflows de integración continua se encuentran en la carpeta
`.github/workflows/` y permiten comprobar el funcionamiento del
código y detectar errores al incorporar nuevos cambios mediante
push y Pull Requests.

## Ejecución de pruebas en local

Para ejecutar las pruebas automatizadas con el entorno virtual
activado:

```bash
python -m pytest tests/
```

En Windows, también se pueden ejecutar sin activar el entorno:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/
```

## Visualización gráfica y verificación de la aplicación

Para iniciar la interfaz gráfica del proyecto:

```bash
python -m src.app
```

Desde la aplicación se puede cargar un archivo CSV,
visualizar la demanda real, programada y prevista,
y consultar las desviaciones de la demanda.

Para ejecutar las pruebas específicas de visualización:

```bash
python -m pytest tests/test_plots.py -v
```

Para realizar las pruebas de regresión y comprobar
la cobertura del código:

```bash
python -m pytest tests/ --cov=src --cov-report=term-missing
```


\## Equipo de desarrollo



\- Olalla Pérez Barrientos

\- Antía Pita Mariño

\- Emanuelly Vitória Santos Ribeiro De Carvalho

\- Gabriel Vitor Lopes Gonçalves

\- Vionta Silva Domínguez

