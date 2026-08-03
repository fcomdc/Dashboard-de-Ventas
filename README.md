# AdventureWorks SalesLT - Executive Sales Dashboard

Este proyecto es un dashboard interactivo de ventas ejecutivas desarrollado utilizando la base de datos de AdventureWorks (esquema `SalesLT`) e implementando un Data Warehouse (`dw`) con un modelo de estrella (Star Schema) optimizado para análisis Kimball.

## 🚀 Tecnologías Utilizadas
- **Base de Datos**: MS SQL Server (Desplegado en Somee).
- **Data Warehouse**: Modelado de estrella relacional en el esquema `dw`.
- **Backend**: Python (Flask) con `pymssql` para consultas directas al Data Warehouse y endpoints JSON.
- **Frontend**: HTML5 Semántico, CSS3 (Diseño Vanilla Glassmorphic Dark Mode) y JavaScript (ES6).
- **Gráficos**: **Chart.js** (mediante CDN) con renderizados interactivos y animaciones de carga.

---

## 🛠️ Instrucciones de Ejecución Local

### Prerrequisitos
Tener instalado Python 3.10 o superior.

### 1. Clonar o Descargar el Proyecto
Asegúrate de que los archivos estén en tu máquina, por ejemplo en:
`C:\Users\fm469\Downloads\sales-dashboard`

### 2. Instalar Dependencias
Instala los paquetes necesarios en tu terminal:
```bash
pip install pymssql flask pandas
```

### 3. Poblado y Configuración del Data Warehouse (ETL)
Para ejecutar la creación de tablas y el proceso de extracción, transformación y carga (ETL), ejecuta el script:
```bash
python create_dw.py
```
Esto creará el esquema `dw` y cargará los datos históricos de clientes, productos, fechas, geografía y vendedores directamente en el Data Warehouse.

### 4. Lanzar el Servidor Local
Para inicializar la aplicación Flask, ejecuta:
```bash
python app.py
```

El servidor web se abrirá localmente. Abre tu navegador e ingresa a:
👉 **[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

---

## 🔌 Datos de Conexión (Data Warehouse en Somee)
- **Servidor (Data Source)**: `Adventure2025Fran.mssql.somee.com`
- **Base de Datos (Initial Catalog)**: `Adventure2025Fran`
- **Usuario (User ID)**: `francisco_md_c_SQLLogin_1`
- **Contraseña (Password)**: `w8ii6zmztb`
- **Cadena de Conexión de Solo Lectura / DW**:
`workstation id=Adventure2025Fran.mssql.somee.com;packet size=4096;user id=francisco_md_c_SQLLogin_1;pwd=w8ii6zmztb;data source=Adventure2025Fran.mssql.somee.com;persist security info=False;initial catalog=Adventure2025Fran;TrustServerCertificate=True`

---

## 📊 Reportes Disponibles en el Dashboard

1. **Rendimiento Geográfico y por Tienda**:
   - Total de ingresos y volumen de productos agrupado por País, Región (Estado/Provincia) y Tienda (Cliente Corporativo B2B).
   - Filtro interactivo por país que actualiza los datos en tiempo real.
2. **Productos y Tendencias**:
   - Clasificación por categorías de productos en un gráfico circular de participación de ingresos.
   - Histograma horizontal de los 10 productos más vendidos y tablas de detalles de subcategorías.
3. **Vendedores y Clientes**:
   - Leaderboard animado con avatares de los vendedores del Data Warehouse (mapeado de usuarios de AdventureWorks a nombres completos) y distribución de ventas por territorio.
   - Ranking de los 15 principales clientes corporativos (B2B) y de compra directa (B2C).
