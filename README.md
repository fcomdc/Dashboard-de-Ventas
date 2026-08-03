# AdventureWorks SalesLT - Executive Sales Dashboard

## 🖥️ Vista Previa del Dashboard

### Panel Principal

![Dashboard Principal](images/Captura%20de%20pantalla%202026-08-02%20225518.png)

_Vista general del dashboard ejecutivo de ventas_

---

### Análisis de Ventas y Productos

![Gráficos de Ventas](images/Captura%20de%20pantalla%202026-08-02%20225607.png)

_Gráficos interactivos de ventas por categoría y tendencias_

---

### Ranking de Vendedores

![Leaderboard de Vendedores](images/Captura%20de%20pantalla%202026-08-02%20225640.png)

_Top vendedores y distribución por territorio_

---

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
