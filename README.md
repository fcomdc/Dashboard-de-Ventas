================================================================================
📊 ADVENTUREWORKS SALESLT - EXECUTIVE SALES DASHBOARD
================================================================================
Dashboard interactivo de ventas ejecutivas con Data Warehouse en modelo estrella (Kimball)

================================================================================
📋 ÍNDICE
================================================================================

1. Descripción del Proyecto
2. Tecnologías Utilizadas
3. Estructura del Data Warehouse
4. Demo en Vivo
5. Instrucciones de Ejecución Local
6. Reportes Disponibles
7. Vista Previa del Dashboard
8. Enlaces Importantes
9. Contacto

================================================================================
📝 DESCRIPCIÓN DEL PROYECTO
================================================================================

Este proyecto es un dashboard ejecutivo de ventas desarrollado utilizando la base 
de datos AdventureWorks (esquema SalesLT) e implementando un Data Warehouse (dw) 
con un modelo de estrella (Star Schema) optimizado para análisis según la 
metodología Kimball.

El sistema permite a los ejecutivos visualizar:
- Rendimiento geográfico y por tienda
- Análisis de productos y tendencias
- Ranking de vendedores y clientes

El dashboard cuenta con filtros interactivos, gráficos dinámicos y una interfaz 
moderna con diseño Glassmorphic Dark Mode.

================================================================================
🚀 TECNOLOGÍAS UTILIZADAS
================================================================================

Capa                | Tecnología                    | Versión
--------------------|-------------------------------|----------
Base de Datos       | MS SQL Server (Somee)         | 2019+
Data Warehouse      | Modelado estrella (Kimball)   | -
Backend             | Python (Flask)                | 3.10+
ORM/Driver          | pymssql                       | Última
Procesamiento       | Pandas                        | Última
Frontend            | HTML5, CSS3, JavaScript (ES6) | -
Gráficos            | Chart.js (CDN)                | 4.x
Control de Versiones| Git + GitHub                  | -

================================================================================
🏗️ ESTRUCTURA DEL DATA WAREHOUSE
================================================================================

El modelo estrella implementado en el esquema dw incluye:

TABLA DE HECHOS:
- FactSales: Almacena las ventas con métricas clave (Cantidad, Precio, Costo, Margen)

TABLAS DE DIMENSIONES:
- DimProduct: Productos, categorías y subcategorías
- DimCustomer: Clientes B2B y B2C
- DimDate: Fechas con atributos (año, mes, trimestre, día)
- DimGeography: País, región, ciudad
- DimSalesPerson: Vendedores y territorios

DIAGRAMA DEL MODELO:
+-------------+     +--------------+
| DimCustomer |---->|              |
+-------------+     |              |
+-------------+     |  FactSales   |
| DimProduct  |---->|              |
+-------------+     |              |
+-------------+     |              |
| DimDate     |---->|              |
+-------------+     +--------------+
+-------------+          |
| DimGeography|----------+
+-------------+
+-------------+
|DimSalesPerson|---------+
+-------------+

================================================================================
🌐 DEMO EN VIVO
================================================================================

🔗 Dashboard Funcional: https://tudashboard.somee.com
(Reemplaza con tu URL real cuando esté desplegado)

================================================================================
🛠️ INSTRUCCIONES DE EJECUCIÓN LOCAL
================================================================================

PRERREQUISITOS:
- Python 3.10 o superior
- Git (opcional, para clonar)
- Conexión a Internet (para instalar dependencias)

1. CLONAR EL REPOSITORIO
   git clone https://github.com/tu-usuario/adventureworks-dashboard.git
   cd adventureworks-dashboard

   O descarga el ZIP desde GitHub y extrae los archivos.

2. INSTALAR DEPENDENCIAS
   pip install pymssql flask pandas

3. CONFIGURAR DATA WAREHOUSE (ETL)
   python create_dw.py

   Este script:
   - Crea el esquema dw en la base de datos
   - Crea todas las tablas de dimensiones y hechos
   - Extrae datos de AdventureWorks SalesLT
   - Transforma y carga los datos en el Data Warehouse

4. INICIAR EL SERVIDOR LOCAL
   python app.py

   El servidor Flask se iniciará en http://127.0.0.1:5000/
   Abre tu navegador y visita: http://127.0.0.1:5000/

5. ESTRUCTURA DE ARCHIVOS
   adventureworks-dashboard/
   ├── app.py                 # Aplicación Flask principal
   ├── create_dw.py           # Script ETL para crear el DW
   ├── templates/
   │   └── index.html         # Dashboard HTML
   ├── static/
   │   ├── css/
   │   │   └── style.css      # Estilos CSS
   │   └── js/
   │       └── dashboard.js   # Lógica JavaScript
   ├── images/                # Capturas de pantalla
   │   ├── Captura de pantalla 2026-08-02 225518.png
   │   ├── Captura de pantalla 2026-08-02 225607.png
   │   └── Captura de pantalla 2026-08-02 225640.png
   └── README.md              # Este archivo

================================================================================
📊 REPORTES DISPONIBLES
================================================================================

1. RENDIMIENTO GEOGRÁFICO Y POR TIENDA
   - Métricas: Total de ingresos y volumen de productos
   - Agrupación: País, Región (Estado/Provincia) y Tienda (Cliente Corporativo B2B)
   - Interactividad: Filtro por país que actualiza los datos en tiempo real
   - Visualización: Tablas dinámicas y gráficos de barras

2. PRODUCTOS Y TENDENCIAS
   - Clasificación: Categorías de productos en gráfico circular de participación de ingresos
   - Top Productos: Histograma horizontal de los 10 productos más vendidos
   - Detalle: Tablas de subcategorías con métricas detalladas

3. VENDEDORES Y CLIENTES
   - Leaderboard: Ranking animado de vendedores con avatares y fotos
   - Distribución: Ventas por territorio
   - Clientes: Ranking de los 15 principales clientes corporativos (B2B) y de compra directa (B2C)

================================================================================
🖥️ VISTA PREVIA DEL DASHBOARD
================================================================================

PANEL PRINCIPAL:
[Dashboard Principal](images/Captura%20de%20pantalla%202026-08-02%20225518.png)
Vista general del dashboard ejecutivo de ventas

ANÁLISIS DE VENTAS Y PRODUCTOS:
[Gráficos de Ventas](images/Captura%20de%20pantalla%202026-08-02%20225607.png)
Gráficos interactivos de ventas por categoría y tendencias

RANKING DE VENDEDORES:
[Leaderboard de Vendedores](images/Captura%20de%20pantalla%202026-08-02%20225640.png)
Top vendedores y distribución por territorio

================================================================================
🔗 ENLACES IMPORTANTES
================================================================================

Recurso                    | URL
---------------------------|--------------------------------------------------
Repositorio GitHub         | https://github.com/tu-usuario/adventureworks-dashboard
Base de Datos (Somee)      | Adventure2025Fran.mssql.somee.com
Dashboard en Vivo          | https://tudashboard.somee.com

DATOS DE CONEXIÓN (SOMEE - DATA WAREHOUSE):

Parámetro      | Valor
---------------|--------------------------------------------------
Servidor       | Adventure2025Fran.mssql.somee.com
Base de Datos  | Adventure2025Fran
Usuario        | francisco_md_c_SQLLogin_1
Contraseña     | w8ii6zmztb

CADENA DE CONEXIÓN COMPLETA:
workstation id=Adventure2025Fran.mssql.somee.com;packet size=4096;user id=francisco_md_c_SQLLogin_1;pwd=w8ii6zmztb;data source=Adventure2025Fran.mssql.somee.com;persist security info=False;initial catalog=Adventure2025Fran;TrustServerCertificate=True

================================================================================
📧 CONTACTO
================================================================================

- Autor: Francisco M.D.
- GitHub: https://github.com/tu-usuario
- LinkedIn: https://linkedin.com/in/tu-perfil
- Email: tu-email@ejemplo.com

================================================================================
⚠️ NOTAS IMPORTANTES
================================================================================

SEGURIDAD:
🔒 Las credenciales de la base de datos NO deberían estar en el README en un 
proyecto real. Considera usar:
- Variables de entorno (.env)
- Azure Key Vault o similar
- Configuración en config.py excluida del repositorio

DESPLIEGUE:
- Asegúrate de que el dashboard esté accesible públicamente antes de compartir 
  el enlace de demostración
- Verifica que la base de datos en Somee esté activa y accesible desde cualquier 
  ubicación
- Comprueba que todos los endpoints de la API funcionen correctamente

MEJORAS FUTURAS:
[ ] Implementar autenticación de usuarios
[ ] Añadir más filtros interactivos (fechas, categorías)
[ ] Exportar reportes a PDF/Excel
[ ] Actualizar datos en tiempo real con WebSockets
[ ] Migrar a Docker para facilitar el despliegue

================================================================================
📄 LICENCIA
================================================================================

Este proyecto es de uso educativo y no tiene una licencia específica asignada.

================================================================================
¡Gracias por visitar el proyecto! ⭐ Si te ha sido útil, no olvides darle una 
estrella en GitHub.
================================================================================
