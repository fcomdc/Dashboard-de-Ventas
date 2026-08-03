import pymssql

# Parámetros de conexión a la base de datos
DB_PARAMS = {
    'server': 'Adventure2025Fran.mssql.somee.com',
    'user': 'francisco_md_c_SQLLogin_1',
    'password': 'w8ii6zmztb',
    'database': 'Adventure2025Fran',
    'autocommit': True
}

# Script SQL para construir y poblar el DWH
DWH_SQL = """
-- 1. Crear el esquema dw
IF NOT EXISTS (SELECT * FROM sys.schemas WHERE name = 'dw')
BEGIN
    EXEC('CREATE SCHEMA dw');
END;
"""

# Dividimos las sentencias SQL porque ciertos comandos como CREATE TABLE deben ejecutarse de forma individual o con autocommit
SENTENCIAS_SQL = [
    # Eliminar tablas existentes (en el orden correcto de dependencia)
    "IF OBJECT_ID('dw.FactSales', 'U') IS NOT NULL DROP TABLE dw.FactSales;",
    "IF OBJECT_ID('dw.DimProduct', 'U') IS NOT NULL DROP TABLE dw.DimProduct;",
    "IF OBJECT_ID('dw.DimCustomer', 'U') IS NOT NULL DROP TABLE dw.DimCustomer;",
    "IF OBJECT_ID('dw.DimGeography', 'U') IS NOT NULL DROP TABLE dw.DimGeography;",
    "IF OBJECT_ID('dw.DimSalesPerson', 'U') IS NOT NULL DROP TABLE dw.DimSalesPerson;",
    "IF OBJECT_ID('dw.DimDate', 'U') IS NOT NULL DROP TABLE dw.DimDate;",
    
    # 1. Crear DimGeography
    """
    CREATE TABLE dw.DimGeography (
        GeographyKey INT IDENTITY(1,1) PRIMARY KEY,
        AddressID INT NOT NULL,
        City VARCHAR(30) NOT NULL,
        StateProvince VARCHAR(50) NOT NULL,
        CountryRegion VARCHAR(50) NOT NULL
    );
    """,
    
    # 2. Crear DimSalesPerson
    """
    CREATE TABLE dw.DimSalesPerson (
        SalesPersonKey INT IDENTITY(1,1) PRIMARY KEY,
        UserName VARCHAR(50) NOT NULL,
        FullName VARCHAR(100) NOT NULL
    );
    """,
    
    # 3. Crear DimCustomer
    """
    CREATE TABLE dw.DimCustomer (
        CustomerKey INT IDENTITY(1,1) PRIMARY KEY,
        CustomerAlternateKey INT NOT NULL,
        CustomerType VARCHAR(10) NOT NULL,
        FullName VARCHAR(150) NOT NULL,
        CompanyName VARCHAR(128) NULL
    );
    """,
    
    # 4. Crear DimProduct
    """
    CREATE TABLE dw.DimProduct (
        ProductKey INT IDENTITY(1,1) PRIMARY KEY,
        ProductAlternateKey INT NOT NULL,
        ProductName VARCHAR(50) NOT NULL,
        ProductNumber VARCHAR(25) NOT NULL,
        Color VARCHAR(15) NULL,
        StandardCost DECIMAL(18,2) NOT NULL,
        ListPrice DECIMAL(18,2) NOT NULL,
        ProductSubcategoryName VARCHAR(50) NULL,
        ProductCategoryName VARCHAR(50) NULL
    );
    """,
    
    # 5. Crear DimDate
    """
    CREATE TABLE dw.DimDate (
        DateKey INT PRIMARY KEY,
        FullDate DATE NOT NULL,
        DayNumberOfMonth INT NOT NULL,
        MonthNumberOfYear INT NOT NULL,
        EnglishMonthName VARCHAR(15) NOT NULL,
        CalendarQuarter INT NOT NULL,
        CalendarYear INT NOT NULL
    );
    """,
    
    # 6. Crear FactSales
    """
    CREATE TABLE dw.FactSales (
        SalesKey INT IDENTITY(1,1) PRIMARY KEY,
        ProductKey INT NOT NULL,
        CustomerKey INT NOT NULL,
        GeographyKey INT NOT NULL,
        SalesPersonKey INT NOT NULL,
        OrderDateKey INT NOT NULL,
        SalesOrderID INT NOT NULL,
        SalesOrderDetailID INT NOT NULL,
        OrderQty INT NOT NULL,
        UnitPrice DECIMAL(18,2) NOT NULL,
        LineTotal DECIMAL(18,2) NOT NULL,
        
        CONSTRAINT FK_FactSales_Product FOREIGN KEY (ProductKey) REFERENCES dw.DimProduct(ProductKey),
        CONSTRAINT FK_FactSales_Customer FOREIGN KEY (CustomerKey) REFERENCES dw.DimCustomer(CustomerKey),
        CONSTRAINT FK_FactSales_Geography FOREIGN KEY (GeographyKey) REFERENCES dw.DimGeography(GeographyKey),
        CONSTRAINT FK_FactSales_SalesPerson FOREIGN KEY (SalesPersonKey) REFERENCES dw.DimSalesPerson(SalesPersonKey),
        CONSTRAINT FK_FactSales_Date FOREIGN KEY (OrderDateKey) REFERENCES dw.DimDate(DateKey)
    );
    """,
    
    # --- SENTENCIAS DE CARGA ETL ---
    
    # Cargar DimGeography
    """
    INSERT INTO dw.DimGeography (AddressID, City, StateProvince, CountryRegion)
    SELECT DISTINCT AddressID, City, StateProvince, CountryRegion
    FROM SalesLT.Address
    WHERE AddressID IN (
        SELECT AddressID FROM SalesLT.CustomerAddress
        UNION
        SELECT ShipToAddressID FROM SalesLT.SalesOrderHeader
        UNION
        SELECT BillToAddressID FROM SalesLT.SalesOrderHeader
    );
    """,
    
    # Cargar DimSalesPerson
    """
    INSERT INTO dw.DimSalesPerson (UserName, FullName)
    SELECT DISTINCT 
        SalesPerson,
        CASE SalesPerson
            WHEN 'adventure-works\david8' THEN 'David Campbell'
            WHEN 'adventure-works\garrett1' THEN 'Garrett Vargas'
            WHEN 'adventure-works\jae0' THEN 'Jae Pak'
            WHEN 'adventure-works\jillian0' THEN 'Jillian Carson'
            WHEN 'adventure-works\josé1' THEN 'José Saraiva'
            WHEN 'adventure-works\jos1' THEN 'José Saraiva'
            WHEN 'adventure-works\linda3' THEN 'Linda Mitchell'
            WHEN 'adventure-works\michael9' THEN 'Michael Blythe'
            WHEN 'adventure-works\pamela0' THEN 'Pamela Ansman-Wolfe'
            WHEN 'adventure-works\shu0' THEN 'Shu Ito'
            ELSE REPLACE(SalesPerson, 'adventure-works\\', '')
        END AS FullName
    FROM SalesLT.Customer
    WHERE SalesPerson IS NOT NULL AND SalesPerson <> '';
    """,
    
    # Cargar DimCustomer
    """
    INSERT INTO dw.DimCustomer (CustomerAlternateKey, CustomerType, FullName, CompanyName)
    SELECT 
        CustomerID AS CustomerAlternateKey,
        CASE WHEN CompanyName IS NULL OR CompanyName = '' THEN 'B2C' ELSE 'B2B' END AS CustomerType,
        CONCAT(ISNULL(Title + ' ', ''), FirstName, ' ', ISNULL(MiddleName + ' ', ''), LastName, ISNULL(' ' + Suffix, '')) AS FullName,
        CompanyName
    FROM SalesLT.Customer;
    """,
    
    # Cargar DimProduct
    """
    INSERT INTO dw.DimProduct (ProductAlternateKey, ProductName, ProductNumber, Color, StandardCost, ListPrice, ProductSubcategoryName, ProductCategoryName)
    SELECT 
        p.ProductID AS ProductAlternateKey,
        p.Name AS ProductName,
        p.ProductNumber,
        p.Color,
        p.StandardCost,
        p.ListPrice,
        CASE WHEN subcat.ParentProductCategoryID IS NULL THEN NULL ELSE subcat.Name END AS ProductSubcategoryName,
        CASE WHEN subcat.ParentProductCategoryID IS NULL THEN subcat.Name ELSE cat.Name END AS ProductCategoryName
    FROM SalesLT.Product p
    LEFT JOIN SalesLT.ProductCategory subcat ON p.ProductCategoryID = subcat.ProductCategoryID
    LEFT JOIN SalesLT.ProductCategory cat ON subcat.ParentProductCategoryID = cat.ProductCategoryID;
    """,
    
    # Cargar DimDate
    """
    WITH DateCTE AS (
        SELECT CAST('2000-01-01' AS DATE) AS CurrentDate
        UNION ALL
        SELECT DATEADD(DAY, 1, CurrentDate)
        FROM DateCTE
        WHERE CurrentDate < '2030-12-31'
    )
    INSERT INTO dw.DimDate (DateKey, FullDate, DayNumberOfMonth, MonthNumberOfYear, EnglishMonthName, CalendarQuarter, CalendarYear)
    SELECT 
        CAST(CONVERT(VARCHAR(8), CurrentDate, 112) AS INT) AS DateKey,
        CurrentDate AS FullDate,
        DATEPART(DAY, CurrentDate) AS DayNumberOfMonth,
        DATEPART(MONTH, CurrentDate) AS MonthNumberOfYear,
        DATENAME(MONTH, CurrentDate) AS EnglishMonthName,
        DATEPART(QUARTER, CurrentDate) AS CalendarQuarter,
        DATEPART(YEAR, CurrentDate) AS CalendarYear
    FROM DateCTE
    OPTION (MAXRECURSION 0);
    """,
    
    # Cargar FactSales
    """
    INSERT INTO dw.FactSales (ProductKey, CustomerKey, GeographyKey, SalesPersonKey, OrderDateKey, SalesOrderID, SalesOrderDetailID, OrderQty, UnitPrice, LineTotal)
    SELECT 
        dp.ProductKey,
        dc.CustomerKey,
        dg.GeographyKey,
        ds.SalesPersonKey,
        CAST(CONVERT(VARCHAR(8), h.OrderDate, 112) AS INT) AS OrderDateKey,
        h.SalesOrderID,
        d.SalesOrderDetailID,
        d.OrderQty,
        d.UnitPrice,
        d.LineTotal
    FROM SalesLT.SalesOrderDetail d
    INNER JOIN SalesLT.SalesOrderHeader h ON d.SalesOrderID = h.SalesOrderID
    INNER JOIN dw.DimProduct dp ON d.ProductID = dp.ProductAlternateKey
    INNER JOIN dw.DimCustomer dc ON h.CustomerID = dc.CustomerAlternateKey
    INNER JOIN dw.DimGeography dg ON h.ShipToAddressID = dg.AddressID
    INNER JOIN SalesLT.Customer c ON h.CustomerID = c.CustomerID
    INNER JOIN dw.DimSalesPerson ds ON c.SalesPerson = ds.UserName;
    """
]

def main():
    try:
        print("Conectando a la base de datos...")
        conn = pymssql.connect(**DB_PARAMS)
        cursor = conn.cursor()
        print("¡Conectado! Iniciando configuración del DWH y ETL...")
        
        # Ejecutar la creación del esquema dw
        cursor.execute(DWH_SQL)
        print("Esquema 'dw' verificado.")
        
        # Ejecutar cada sentencia en orden
        for idx, sql in enumerate(SENTENCIAS_SQL):
            stmt_clean = sql.strip()
            first_line = stmt_clean.split('\\n')[0][:80]
            print(f"Ejecutando paso {idx+1}/{len(SENTENCIAS_SQL)}: {first_line}...")
            cursor.execute(sql)
            
        # Verificar conteos de filas
        consultas_verificacion = {
            'dw.DimGeography': 'SELECT COUNT(*) FROM dw.DimGeography',
            'dw.DimSalesPerson': 'SELECT COUNT(*) FROM dw.DimSalesPerson',
            'dw.DimCustomer': 'SELECT COUNT(*) FROM dw.DimCustomer',
            'dw.DimProduct': 'SELECT COUNT(*) FROM dw.DimProduct',
            'dw.DimDate': 'SELECT COUNT(*) FROM dw.DimDate',
            'dw.FactSales': 'SELECT COUNT(*) FROM dw.FactSales'
        }
        
        print("\nConteo de filas de verificación:")
        for tabla, consulta in consultas_verificacion.items():
            cursor.execute(consulta)
            count = cursor.fetchone()[0]
            print(f" - {tabla}: {count} registros cargados")
            
        print("\n¡Configuración del DWH y ETL completados exitosamente!")
        conn.close()
    except Exception as e:
        print(f"\nError en la ejecución del ETL: {e}")

if __name__ == '__main__':
    main()