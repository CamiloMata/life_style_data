🏋️‍♂️ Dashboard de Análisis de Actividad Física
Este proyecto es un dashboard interactivo construido con Streamlit que permite analizar datos sobre actividad física, quema de calorías, tipos de dieta y ejercicios.

📊 Visualización del Dashboard
(Te recomiendo encarecidamente que tomes una captura de pantalla de tu dashboard en ejecución y la insertes aquí. Un GIF es aún mejor.)

[Inserta una captura de pantalla o GIF de tu dashboard aquí]

🚀 Características Principales
KPIs (Indicadores Clave): Métricas promedio de los datos filtrados, incluyendo Edad, Peso, Altura y BMI (Índice de Masa Corporal).

Filtros Interactivos: El dashboard cuenta con una barra lateral (sidebar) que permite filtrar los datos por:

Género: (Hombre, Mujer, o Todos).

Nivel de Quema: Un filtro condicional que se activa al seleccionar un género específico y permite segmentar por el nivel de calorías quemadas (basado en la columna Burns_Calories_Bin).

Visualizaciones con Plotly:

Gráficos de Torta: Distribución de calorías quemadas por Tipo de Workout y por Tipo de Dieta.

Gráficos de Barras Horizontales: Comparativa del promedio de calorías quemadas (en 30 min) por Parte del Cuerpo y por Ejercicio Específico.

Tabla de Datos: Un resumen detallado de los ejercicios, sus beneficios, grupos musculares objetivo, equipo necesario y series/repeticiones recomendadas.

🛠️ Tecnologías Utilizadas
Python

Streamlit

Pandas

Plotly Express

⚙️ Instalación y Uso Local
Para ejecutar este dashboard en tu máquina local, sigue estos pasos:

Clona el repositorio:

Bash

git clone https://github.com/tu-usuario/life_style_data.git
cd life_style_data.git
Crea un entorno virtual (recomendado):

Bash

python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
Instala las dependencias: (Asegúrate de tener un archivo requirements.txt en tu repositorio)

Bash

pip install -r requirements.txt
Añade los datos: Asegúrate de que tu archivo de datos, Final_data.csv, esté presente en la raíz del repositorio.

Ejecuta la aplicación Streamlit:

Bash

streamlit run dashboard.py
📄 Fuente de Datos
El dashboard utiliza un archivo CSV llamado Final_data.csv.

Nota importante: El script asume que este archivo CSV ya contiene una columna llamada Burns_Calories_Bin, la cual se utiliza para el segundo filtro. Si tu CSV original no la tiene, deberás generarla (por ejemplo, usando pd.cut sobre la columna Burns Calories (per 30 min)) dentro de la función load_data en dashboard.py.

📜 Licencia
Este proyecto está bajo la Licencia MIT. (Puedes cambiar esto por la licencia que prefieras).