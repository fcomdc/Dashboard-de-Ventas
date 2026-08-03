from flask import Flask, jsonify, send_from_directory
import pymssql
import os

app = Flask(__name__)

# Parámetros de conexión a la base de datos
DB_PARAMS = {
    'server': 'Adventure2025Fran.mssql.somee.com',
    'user': 'francisco_md_c_SQLLogin_1',
    'password': 'w8ii6zmztb',
    'database': 'Adventure2025Fran'
}

def ejecutar_consulta(consulta, parametros=None):
    """Función auxiliar para ejecutar una consulta y devolver los resultados como lista de diccionarios"""
    try:
        conn = pymssql.connect(**DB_PARAMS)
        cursor = conn.cursor(as_dict=True)
        if parametros:
            cursor.execute(consulta, parametros)
        else:
            cursor.execute(consulta)
        resultados = cursor.fetchall()
        conn.close()
        return resultados
    except Exception as e:
        print(f"Error en la consulta a la base de datos: {e}")
        return []

# Endpoint para servir la página principal del frontend
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

# Endpoint para servir otros archivos estáticos (css, js)
@app.route('/static/<path:path>')
def servir_estaticos(path):
    return send_from_directory('static', path)

# Reporte 1: Rendimiento Geográfico y Ventas por Tienda
@app.route('/api/reporte1')
def reporte1():
    consulta = """
        SELECT 
            dg.CountryRegion AS Pais,
            dg.StateProvince AS Region,
            ISNULL(dc.CompanyName, 'Consumidor Individual') AS NombreTienda,
            CAST(SUM(f.LineTotal) AS FLOAT) AS IngresosTotales,
            SUM(f.OrderQty) AS VolumenTotal
        FROM dw.FactSales f
        INNER JOIN dw.DimGeography dg ON f.GeographyKey = dg.GeographyKey
        INNER JOIN dw.DimCustomer dc ON f.CustomerKey = dc.CustomerKey
        GROUP BY dg.CountryRegion, dg.StateProvince, dc.CompanyName
        ORDER BY IngresosTotales DESC
    """
    datos = ejecutar_consulta(consulta)
    return jsonify(datos)

# Reporte 2: Rendimiento de Productos y Tendencias Temporales
@app.route('/api/reporte2/productos-top')
def reporte2_productos_top():
    consulta = """
        SELECT TOP 10
            dp.ProductName AS NombreProducto,
            dp.ProductCategoryName AS Categoria,
            SUM(f.OrderQty) AS VolumenTotal,
            CAST(SUM(f.LineTotal) AS FLOAT) AS IngresosTotales
        FROM dw.FactSales f
        INNER JOIN dw.DimProduct dp ON f.ProductKey = dp.ProductKey
        GROUP BY dp.ProductName, dp.ProductCategoryName
        ORDER BY VolumenTotal DESC
    """
    datos = ejecutar_consulta(consulta)
    return jsonify(datos)

@app.route('/api/reporte2/categorias')
def reporte2_categorias():
    consulta = """
        SELECT 
            dp.ProductCategoryName AS Categoria,
            dp.ProductSubcategoryName AS Subcategoria,
            CAST(SUM(f.LineTotal) AS FLOAT) AS IngresosTotales,
            SUM(f.OrderQty) AS VolumenTotal
        FROM dw.FactSales f
        INNER JOIN dw.DimProduct dp ON f.ProductKey = dp.ProductKey
        GROUP BY dp.ProductCategoryName, dp.ProductSubcategoryName
        ORDER BY IngresosTotales DESC
    """
    datos = ejecutar_consulta(consulta)
    return jsonify(datos)

@app.route('/api/reporte2/linea-tiempo')
def reporte2_linea_tiempo():
    # Dado que todas las órdenes son del 2008-06-01, simulamos/devolvemos la línea de tiempo de las órdenes.
    # Para hacerlo interesante, agrupamos por Día, Semana o Mes si hubiera un rango,
    # pero como es solo 2008-06-01, lo agregamos para mostrar la tendencia.
    consulta = """
        SELECT 
            d.CalendarYear AS Anio,
            d.EnglishMonthName AS NombreMes,
            d.CalendarQuarter AS Trimestre,
            dp.ProductCategoryName AS Categoria,
            CAST(SUM(f.LineTotal) AS FLOAT) AS IngresosTotales,
            SUM(f.OrderQty) AS VolumenTotal
        FROM dw.FactSales f
        INNER JOIN dw.DimProduct dp ON f.ProductKey = dp.ProductKey
        INNER JOIN dw.DimDate d ON f.OrderDateKey = d.DateKey
        GROUP BY d.CalendarYear, d.EnglishMonthName, d.CalendarQuarter, dp.ProductCategoryName
        ORDER BY Anio
    """
    datos = ejecutar_consulta(consulta)
    return jsonify(datos)

# Reporte 3: Rendimiento de Vendedores y Clientes
@app.route('/api/reporte3/vendedores')
def reporte3_vendedores():
    consulta = """
        SELECT 
            ds.FullName AS NombreVendedor,
            dg.CountryRegion AS Territorio,
            CAST(SUM(f.LineTotal) AS FLOAT) AS IngresosTotales,
            SUM(f.OrderQty) AS VolumenTotal
        FROM dw.FactSales f
        INNER JOIN dw.DimSalesPerson ds ON f.SalesPersonKey = ds.SalesPersonKey
        INNER JOIN dw.DimGeography dg ON f.GeographyKey = dg.GeographyKey
        GROUP BY ds.FullName, dg.CountryRegion
        ORDER BY IngresosTotales DESC
    """
    datos = ejecutar_consulta(consulta)
    return jsonify(datos)

@app.route('/api/reporte3/clientes')
def reporte3_clientes():
    consulta = """
        SELECT TOP 15
            dc.FullName AS NombreCliente,
            dc.CustomerType AS TipoCliente,
            ISNULL(dc.CompanyName, 'Consumidor Individual') AS NombreEmpresa,
            CAST(SUM(f.LineTotal) AS FLOAT) AS IngresosTotales,
            SUM(f.OrderQty) AS VolumenTotal
        FROM dw.FactSales f
        INNER JOIN dw.DimCustomer dc ON f.CustomerKey = dc.CustomerKey
        GROUP BY dc.FullName, dc.CustomerType, dc.CompanyName
        ORDER BY IngresosTotales DESC
    """
    datos = ejecutar_consulta(consulta)
    return jsonify(datos)

# Endpoint de KPIs Globales
@app.route('/api/kpis')
def kpis():
    consulta = """
        SELECT 
            CAST(SUM(f.LineTotal) AS FLOAT) AS VentasTotales,
            SUM(f.OrderQty) AS UnidadesTotales,
            COUNT(DISTINCT f.SalesOrderID) AS OrdenesTotales,
            (SELECT COUNT(DISTINCT CustomerKey) FROM dw.FactSales) AS ClientesActivos
        FROM dw.FactSales f
    """
    datos = ejecutar_consulta(consulta)
    if datos:
        return jsonify(datos[0])
    return jsonify({
        'VentasTotales': 0,
        'UnidadesTotales': 0,
        'OrdenesTotales': 0,
        'ClientesActivos': 0
    })

if __name__ == '__main__':
    # Asegurar que el directorio estático exista
    os.makedirs('static', exist_ok=True)
    app.run(debug=True, port=5000)