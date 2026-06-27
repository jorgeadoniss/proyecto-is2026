import pulp
import pandas as pd


def resolver_optimizacion(df, presupuesto_total):
    """
    Motor de optimización lineal para Equi-Tech Analytics.
    DF debe tener las columnas: 'nombre', 'genero', 'sueldo_actual', 'desempeño'
    """
    # 1. Definir el problema de minimización
    prob = pulp.LpProblem("Equidad_Salarial", pulp.LpMinimize)

    # 2. Definir variables (Ajuste para cada empleado)
    n = len(df)
    ajustes = [pulp.LpVariable(f"ajuste_{i}", lowBound=0) for i in range(n)]

    # 3. Definir salarios meta (sueldo lógico según desempeño)
    # Ejemplo: 200.000 * nota desempeño
    df['sueldo_meta'] = df['desempeño'] * 200000 
    
    # 4. Función objetivo: Minimizar la brecha cuadrática
    prob += pulp.lpSum([(df['sueldo_actual'][i] + ajustes[i] - df['sueldo_meta'][i])**2 for i in range(n)])

    # 5. Restricción presupuestaria
    prob += pulp.lpSum(ajustes) <= presupuesto_total

    # 6. Resolver
    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    # 7. Retornar los nuevos sueldos
    df['nuevo_sueldo'] = [df['sueldo_actual'][i] + ajustes[i].varValue for i in range(n)]
    return df

    # Exportar a CSV (Estandarización de caracteres latinos para interoperabilidad - ISO 9001)
df_innovacorp.to_csv('datos_empresa.csv', index=False, encoding='utf-8-sig')
print("¡Éxito! Base de datos hiperrealista de InnovaCorp Chile generada: 'datos_empresa.csv'")