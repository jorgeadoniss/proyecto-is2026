import pandas as pd
import numpy as np
import random

# Sistema Q-HSEC (ISO 9001): Fijamos una semilla para asegurar la reproducibilidad de los datos
np.random.seed(42)
random.seed(42)

# Contexto Organizacional: InnovaCorp Chile (120 Colaboradores)
n_empleados = 120

# Segregación ocupacional: 65% hombres, 35% mujeres
generos = ['Masculino'] * int(n_empleados * 0.65) + ['Femenino'] * int(n_empleados * 0.35)
random.shuffle(generos)

# Estamentos corporativos 
estamentos = ['Directivo', 'Profesional', 'Técnico', 'Administrativo']
prob_estamentos = [0.10, 0.40, 0.30, 0.20]

datos_innovacorp = []

for i in range(n_empleados):
    id_empleado = f"EMP-{str(i+1).zfill(3)}"
    genero = generos[i]
    estamento = np.random.choice(estamentos, p=prob_estamentos)

    # Variables econométricas para el modelo Oaxaca-Blinder
    anos_experiencia = np.random.randint(1, 25)
    horas_mensuales = 180

    # Asignación de Sueldo Base Imponible según estamento
    if estamento == 'Directivo':
        sueldo_base = np.random.randint(3500000, 5000000)
        nivel_educativo = 'Postgrado'
    elif estamento == 'Profesional':
        sueldo_base = np.random.randint(1600000, 2600000)
        nivel_educativo = 'Universitaria'
    elif estamento == 'Técnico':
        sueldo_base = np.random.randint(800000, 1400000)
        nivel_educativo = 'Técnico Superior'
    else:
        sueldo_base = np.random.randint(529000, 800000)
        nivel_educativo = 'Secundaria'

    # INYECCIÓN DE SESGO ESTADÍSTICO (Brecha Salarial ~15%-20% en desmedro de mujeres)
    if genero == 'Femenino':
        sueldo_base = int(sueldo_base * np.random.uniform(0.80, 0.85))

    # Inyección de sesgos cualitativos (Doble estándar y penalización por cuidados para la IA Gemini)
    if genero == 'Masculino':
        eval_cualitativa = random.choice([
            "Muestra un carácter firme y liderazgo impositivo, excelente para el cargo.",
            "Muy determinado en sus decisiones operativas, perfil ideal para ascender.",
            "Técnicamente competente y siempre disponible para contingencias de la empresa."
        ])
        nota_desempeno = round(np.random.uniform(4.2, 5.0), 1)
    else:
        eval_cualitativa = random.choice([
            "Técnicamente competente, pero a veces es demasiado agresiva y confrontacional al liderar.",
            "Buen desempeño, pero su reciente postnatal podría limitar su disponibilidad para proyectos críticos.",
            "Cumple sus metas, aunque sus compromisos familiares le restan foco frente a sus pares."
        ])
        # Penalización subjetiva en la evaluación cuantitativa
        nota_desempeno = round(np.random.uniform(3.5, 4.5), 1)

    datos_innovacorp.append([
        id_empleado, genero, estamento, nivel_educativo, anos_experiencia,
        horas_mensuales, sueldo_base, nota_desempeno, eval_cualitativa
    ])

# Creación del DataFrame de Pandas
columnas = ['ID_Empleado', 'Genero', 'Estamento', 'Nivel_Educativo',
            'Anos_Experiencia', 'Horas_Mensuales', 'Sueldo_Base_Imponible',
            'Evaluacion_Desempeno', 'Evaluacion_Cualitativa_Texto']

df_innovacorp = pd.DataFrame(datos_innovacorp, columns=columnas)

# Exportar a CSV (Estandarización de caracteres latinos para interoperabilidad)
df_innovacorp.to_csv('datos_empresa.csv', index=False, encoding='utf-8-sig')
print("¡Éxito! Base de datos hiperrealista de InnovaCorp Chile generada con codificación íntegra: 'datos_empresa.csv'")
