import streamlit as st
import pandas as pd
import plotly.express as px

# --- Configuración de la Página ---
st.set_page_config(
    page_title="Análisis de Actividad Física",
    page_icon="🏋️‍♂️",
    layout="wide"
)

# --- Carga de Datos ---
@st.cache_data
def load_data(file_path):
    """
    Carga y limpia los datos desde un archivo CSV.
    """
    try:
        data = pd.read_csv(file_path)
        numeric_cols = ['Age', 'Weight (kg)', 'Height (m)', 'BMI', 'Calories_Burned', 'Burns Calories (per 30 min)']
        for col in numeric_cols:
            data[col] = pd.to_numeric(data[col], errors='coerce')
        
        data.dropna(subset=numeric_cols, inplace=True)
        
        # Mapeo de Género
        gender_map = {'Male': 'Hombre', 'Female': 'Mujer'}
        data['Género'] = data['Gender'].map(gender_map).fillna(data['Gender'])
        
        return data
    except FileNotFoundError:
        st.error(f"Error: No se encontró el archivo en la ruta: {file_path}")
        return None
    except Exception as e:
        st.error(f"Error al cargar los datos: {e}")
        return None

# Cargar los datos
df = load_data("Final_data.csv")

if df is None:
    st.stop()

# --- Barra Lateral (Sidebar) de Filtros ---
st.sidebar.header("Filtros Interactivos 🕵️")

# --- MODIFICACIÓN: Filtro 1: Género (Opción Única con st.radio) ---
st.sidebar.markdown("#### Filtro por Género")

# Obtenemos las opciones únicas de la nueva columna 'Género'
gender_options_list = df['Género'].dropna().unique().tolist()
# Añadimos 'Todos' al principio de la lista
filter_options_gender = ['Todos'] + gender_options_list

# Usamos st.radio para selección única
selected_gender = st.sidebar.radio(
    'Selecciona Género:',
    options=filter_options_gender,
    index=0  # Por defecto, 'Todos' (índice 0) está seleccionado
)

# --- MODIFICACIÓN: Filtro 2: Nivel de Quema (Opción Única con st.selectbox) ---
st.sidebar.markdown("#### Filtro por Nivel de Quema")

# Por defecto, la selección del bin será 'Todos'
selected_burns_bin = 'Todos'

# Este filtro solo se mostrará/aplicará si 'Todos' NO está seleccionado en Género
if selected_gender == 'Todos':
    st.sidebar.info("Mostrando todos los datos. \nEl filtro de 'Nivel de Quema' se ignora.")
else:
    # Si se selecciona un género específico, mostramos el filtro de quema
    burns_bin_options_list = df['Burns_Calories_Bin'].dropna().unique().tolist()
    # Añadimos 'Todos' a este filtro también
    filter_options_bins = ['Todos'] + burns_bin_options_list
    
    # Usamos st.selectbox para selección única
    selected_burns_bin = st.sidebar.selectbox(
        'Selecciona Nivel de Quema (Bin):',
        options=filter_options_bins,
        index=0 # Por defecto, 'Todos'
    )

# --- MODIFICACIÓN: Lógica de Filtrado (más simple) ---

# 1. Empezamos con el dataframe completo
df_filtered = df.copy()

# 2. Aplicamos el filtro de Género (si no es 'Todos')
if selected_gender != 'Todos':
    df_filtered = df_filtered[df_filtered['Género'] == selected_gender]
    
    # 3. Aplicamos el filtro de Nivel de Quema (si no es 'Todos')
    # Este filtro SÓLO se aplica si el filtro de Género ya está activo
    if selected_burns_bin != 'Todos':
        df_filtered = df_filtered[df_filtered['Burns_Calories_Bin'] == selected_burns_bin]

# Si selected_gender es 'Todos', los pasos 2 y 3 se omiten y df_filtered sigue siendo el df completo.

# --- Contenido Principal del Dashboard ---
st.title("🏋️‍♂️ Análisis de Actividad Física y Quema de Calorías")

if df_filtered.empty:
    st.warning("No hay datos disponibles para los filtros seleccionados. Por favor, ajusta tu selección.")
    st.stop()

# --- Sección 1: Indicadores Promedio (KPIs) ---
st.subheader("Indicadores Promedio Generales")
# (El resto del código de métricas, gráficos y tabla no necesita cambios)

avg_age = df_filtered['Age'].mean()
avg_weight = df_filtered['Weight (kg)'].mean()
avg_height = df_filtered['Height (m)'].mean()
avg_bmi = df_filtered['BMI'].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Edad Promedio", f"{avg_age:.1f} años")
col2.metric("Peso Promedio", f"{avg_weight:.2f} kg")
col3.metric("Altura Promedio", f"{avg_height:.2f} m")
col4.metric("BMI Promedio", f"{avg_bmi:.2f}")

st.divider()

# --- Sección 2: Visualizaciones de Gráficos ---
st.subheader("Visualizaciones Clave")

fig_col1, fig_col2 = st.columns(2)

# Gráfico 1: Torta (Workout_Type vs Calories_Burned)
with fig_col1:
    st.markdown("##### Calorías por Tipo de Workout")
    df_pie_workout = df_filtered.groupby('Workout_Type')['Calories_Burned'].sum().reset_index()
    
    fig_pie1 = px.pie(
        df_pie_workout,
        names='Workout_Type',
        values='Calories_Burned',
        title='Distribución de Calorías Quemadas por Workout'
    )
    fig_pie1.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig_pie1, use_container_width=True)

# Gráfico 2: Torta (Diet_Type vs Calories_Burned)
with fig_col2:
    st.markdown("##### Calorías por Tipo de Dieta")
    df_pie_diet = df_filtered.groupby('diet_type')['Calories_Burned'].sum().reset_index()
    
    fig_pie2 = px.pie(
        df_pie_diet,
        names='diet_type',
        values='Calories_Burned',
        title='Distribución de Calorías Quemadas por Dieta'
    )
    fig_pie2.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig_pie2, use_container_width=True)

st.markdown("---")

# Gráfico 3: Barras Horizontales (Body Part)
fig_col3, fig_col4 = st.columns(2)

with fig_col3:
    st.markdown("##### Quema de Calorías Promedio por Parte del Cuerpo")
    df_bar_body = df_filtered.groupby('Body Part')['Burns Calories (per 30 min)'].mean().reset_index()
    df_bar_body = df_bar_body.sort_values(by='Burns Calories (per 30 min)', ascending=True)

    fig_bar1 = px.bar(
        df_bar_body,
        x='Burns Calories (per 30 min)',
        y='Body Part',
        orientation='h',
        title='Promedio de Quema de Calorías (30 min)',
        text='Burns Calories (per 30 min)'
    )
    fig_bar1.update_traces(texttemplate='%{x:.2f}', textposition='outside')
    st.plotly_chart(fig_bar1, use_container_width=True)

# Gráfico 4: Barras Horizontales (Workout)
with fig_col4:
    st.markdown("##### Quema de Calorías Promedio por Workout Específico")
    df_bar_workout = df_filtered.groupby('Workout')['Burns Calories (per 30 min)'].mean().reset_index()
    df_bar_workout = df_bar_workout.sort_values(by='Burns Calories (per 30 min)', ascending=True)

    fig_bar2 = px.bar(
        df_bar_workout,
        x='Burns Calories (per 30 min)',
        y='Workout',
        orientation='h',
        title='Promedio de Quema de Calorías (30 min)',
        text='Burns Calories (per 30 min)'
    )
    fig_bar2.update_traces(texttemplate='%{x:.2f}', textposition='outside')
    st.plotly_chart(fig_bar2, use_container_width=True)

st.divider()

# --- Sección 3: Tabla Resumen ---
st.subheader("Resumen de Ejercicios y Beneficios")

columns_to_show = [
    'Name of Exercise',
    'Benefit',
    'Target Muscle Group',
    'Equipment Needed',
    'Type of Muscle',
    'Sets',
    'Reps'
]

df_table = df_filtered[columns_to_show].drop_duplicates()

st.dataframe(df_table, use_container_width=True)