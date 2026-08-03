// Estado global para gráficos y datos
const state = {
  activeTab: "geography",
  kpis: null,
  report1Data: [],
  report2Products: [],
  report2Categories: [],
  report2Timeline: [],
  report3Salespersons: [],
  report3Customers: [],
  charts: {}, // Mapa de instancias de gráficos
  filters: {
    country: "all",
  },
};

// Selectores del documento (elementos HTML)
const elements = {
  tabs: document.querySelectorAll(".menu-item"),
  viewPanes: document.querySelectorAll(".view-pane"),
  pageTitle: document.getElementById("page-title"),
  pageSubtitle: document.getElementById("page-subtitle"),
  countryFilter: document.getElementById("country-filter"),
  kpiSales: document.getElementById("kpi-sales"),
  kpiVolume: document.getElementById("kpi-volume"),
  kpiOrders: document.getElementById("kpi-orders"),
  kpiCustomers: document.getElementById("kpi-customers"),
  storeTableBody: document.querySelector("#table-store-sales tbody"),
  categoryTableBody: document.querySelector(
    "#table-category-performance tbody"
  ),
  customerTableBody: document.querySelector("#table-top-customers tbody"),
  salespersonList: document.getElementById("salesperson-list"),
};

// Colores para los gráficos
const chartColors = {
  primary: "#00F0FF",
  secondary: "#9d4edd",
  success: "#10b981",
  warning: "#f59e0b",
  neutral: "#6b7280",
  gradients: [
    "#00F0FF",
    "#7b2cbf",
    "#2ec4b6",
    "#e0aaff",
    "#ff9f1c",
    "#4361ee",
    "#f72585",
    "#4cc9f0",
  ],
};

// Utilidades de formato
const formatCurrency = (val) => {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
  }).format(val);
};

const formatNumber = (val) => {
  return new Intl.NumberFormat("en-US").format(val);
};

// Inicializar la Aplicación
document.addEventListener("DOMContentLoaded", () => {
  setupTabListeners();
  setupFilterListeners();
  loadDashboardData();
});

// Configurar los clics en la navegación de pestañas
function setupTabListeners() {
  elements.tabs.forEach((tab) => {
    tab.addEventListener("click", (e) => {
      e.preventDefault();
      const targetHref = tab.getAttribute("href");
      const tabName = targetHref.substring(1);

      // Cambiar pestañas (activas/inactivas)
      elements.tabs.forEach((t) => t.classList.remove("active"));
      tab.classList.add("active");

      // Cambiar paneles de vista
      elements.viewPanes.forEach((pane) => {
        pane.classList.remove("active");
        if (pane.id === `view-${tabName}`) {
          pane.classList.add("active");
        }
      });

      state.activeTab = tabName;
      updateHeaderTitles();
      renderActiveView();
    });
  });
}

// Actualizar los títulos en el encabezado
function updateHeaderTitles() {
  if (state.activeTab === "geography") {
    elements.pageTitle.textContent = "Rendimiento Geográfico y por Tienda";
    elements.pageSubtitle.textContent =
      "Monitoreo de ingresos y distribución física de ventas";
  } else if (state.activeTab === "products") {
    elements.pageTitle.textContent = "Análisis de Productos y Categorías";
    elements.pageSubtitle.textContent =
      "Monitoreo de catálogo de productos y volumen de facturación";
  } else if (state.activeTab === "salespersons") {
    elements.pageTitle.textContent = "Desempeño de Vendedores y Clientes";
    elements.pageSubtitle.textContent =
      "Ranking de líderes comerciales y principales cuentas corporativas";
  }
}

// Configurar los listeners de los filtros
function setupFilterListeners() {
  elements.countryFilter.addEventListener("change", (e) => {
    state.filters.country = e.target.value;
    renderActiveView();
  });
}

// Cargar los datos del DWH (Data Warehouse) desde la API
async function loadDashboardData() {
  try {
    // Obtener KPIs
    const kpisRes = await fetch("/api/kpis");
    state.kpis = await kpisRes.json();
    updateKPIsUI();

    // Obtener Reporte 1 (RUTA CAMBIADA A ESPAÑOL)
    const r1Res = await fetch("/api/reporte1");
    state.report1Data = await r1Res.json();
    populateCountryFilter();

    // Obtener Reporte 2 (RUTAS CAMBIADAS A ESPAÑOL)
    const r2ProdRes = await fetch("/api/reporte2/productos-top");
    state.report2Products = await r2ProdRes.json();

    const r2CatRes = await fetch("/api/reporte2/categorias");
    state.report2Categories = await r2CatRes.json();

    // Obtener Reporte 3 (RUTAS CAMBIADAS A ESPAÑOL)
    const r3SalesRes = await fetch("/api/reporte3/vendedores");
    state.report3Salespersons = await r3SalesRes.json();

    const r3CustRes = await fetch("/api/reporte3/clientes");
    state.report3Customers = await r3CustRes.json();

    // Renderizar la vista inicial
    renderActiveView();
  } catch (e) {
    console.error("Error al cargar los datos del dashboard:", e);
  }
}

// Actualizar las tarjetas de estadísticas (KPIs) - Nombres de columna cambiados a español
function updateKPIsUI() {
  if (!state.kpis) return;
  elements.kpiSales.textContent = formatCurrency(state.kpis.VentasTotales);
  elements.kpiVolume.textContent = formatNumber(state.kpis.UnidadesTotales);
  elements.kpiOrders.textContent = formatNumber(state.kpis.OrdenesTotales);
  elements.kpiCustomers.textContent = formatNumber(state.kpis.ClientesActivos);
}

// Poblar el menú desplegable de filtro de países
function populateCountryFilter() {
  const countries = [...new Set(state.report1Data.map((item) => item.Pais))];
  elements.countryFilter.innerHTML =
    '<option value="all">Todos los Países</option>';
  countries.forEach((country) => {
    const opt = document.createElement("option");
    opt.value = country;
    opt.textContent = country;
    elements.countryFilter.appendChild(opt);
  });
}

// Función auxiliar para destruir un gráfico antes de volver a renderizarlo
function destroyChart(chartId) {
  if (state.charts[chartId]) {
    state.charts[chartId].destroy();
    delete state.charts[chartId];
  }
}

// Renderizar datos según la pestaña seleccionada y los filtros
function renderActiveView() {
  if (state.activeTab === "geography") {
    renderGeographyReport();
  } else if (state.activeTab === "products") {
    renderProductsReport();
  } else if (state.activeTab === "salespersons") {
    renderSalespersonsReport();
  }
}

// ==========================================
// REPORTE 1: RENDERIZADO DEL REPORTE GEOGRÁFICO
// ==========================================
function renderGeographyReport() {
  // Filtrar datos por país si está seleccionado
  const filteredData =
    state.filters.country === "all"
      ? state.report1Data
      : state.report1Data.filter((item) => item.Pais === state.filters.country);

  // 1. Agrupar por Región para los gráficos (Nombres cambiados a español)
  const regionSummary = {};
  filteredData.forEach((item) => {
    const key = `${item.Region} (${item.Pais})`;
    if (!regionSummary[key]) {
      regionSummary[key] = { revenue: 0, volume: 0 };
    }
    regionSummary[key].revenue += item.IngresosTotales;
    regionSummary[key].volume += item.VolumenTotal;
  });

  const labels = Object.keys(regionSummary);
  const revenues = labels.map((l) => regionSummary[l].revenue);
  const volumes = labels.map((l) => regionSummary[l].volume);

  // Gráfico 1: Ingresos por Región
  destroyChart("geoRevenue");
  const ctx1 = document.getElementById("chart-geo-revenue").getContext("2d");
  state.charts.geoRevenue = new Chart(ctx1, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Ingresos ($)",
          data: revenues,
          backgroundColor: chartColors.primary,
          borderColor: chartColors.primary,
          borderWidth: 1,
          borderRadius: 6,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
      },
      scales: {
        y: {
          grid: { color: "rgba(255, 255, 255, 0.05)" },
          ticks: { color: "#9CA3AF", callback: (val) => formatCurrency(val) },
        },
        x: {
          grid: { display: false },
          ticks: { color: "#9CA3AF" },
        },
      },
    },
  });

  // Gráfico 2: Volumen por Región
  destroyChart("geoVolume");
  const ctx2 = document.getElementById("chart-geo-volume").getContext("2d");
  state.charts.geoVolume = new Chart(ctx2, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Artículos Vendidos",
          data: volumes,
          backgroundColor: chartColors.secondary,
          borderColor: chartColors.secondary,
          borderWidth: 1,
          borderRadius: 6,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
      },
      scales: {
        y: {
          grid: { color: "rgba(255, 255, 255, 0.05)" },
          ticks: { color: "#9CA3AF" },
        },
        x: {
          grid: { display: false },
          ticks: { color: "#9CA3AF" },
        },
      },
    },
  });

  // Tabla: Rendimiento de Tiendas (Nombres cambiados a español)
  elements.storeTableBody.innerHTML = "";

  // Ordenar datos filtrados por ingresos
  const sortedStores = [...filteredData].sort(
    (a, b) => b.IngresosTotales - a.IngresosTotales
  );

  sortedStores.forEach((item, index) => {
    const row = document.createElement("tr");
    row.innerHTML = `
            <td><strong>#${index + 1}</strong></td>
            <td>${item.NombreTienda}</td>
            <td>${item.Region}</td>
            <td>${item.Pais}</td>
            <td>${formatNumber(item.VolumenTotal)}</td>
            <td><strong>${formatCurrency(item.IngresosTotales)}</strong></td>
        `;
    elements.storeTableBody.appendChild(row);
  });
}

// ==========================================
// REPORTE 2: RENDERIZADO DEL REPORTE DE PRODUCTOS
// ==========================================
function renderProductsReport() {
  // Datos del gráfico de distribución de categorías (Nombres a español)
  const catLabels = state.report2Categories.map((c) => c.Categoria);
  // Suma de categorías únicas
  const catMap = {};
  state.report2Categories.forEach((c) => {
    catMap[c.Categoria] = (catMap[c.Categoria] || 0) + c.IngresosTotales;
  });
  const categories = Object.keys(catMap);
  const categoryRevenues = categories.map((cat) => catMap[cat]);

  // Gráfico 1: Gráfico de Donut de Categorías
  destroyChart("productCat");
  const ctx1 = document
    .getElementById("chart-product-categories")
    .getContext("2d");
  state.charts.productCat = new Chart(ctx1, {
    type: "doughnut",
    data: {
      labels: categories,
      datasets: [
        {
          data: categoryRevenues,
          backgroundColor: chartColors.gradients,
          borderWidth: 1,
          borderColor: "rgba(18, 25, 43, 0.8)",
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: "bottom",
          labels: { color: "#9CA3AF", font: { family: "Plus Jakarta Sans" } },
        },
      },
    },
  });

  // Gráfico 2: Gráfico de Barras de Productos Top (Nombres a español)
  const prodLabels = state.report2Products.map(
    (p) => p.NombreProducto.substring(0, 22) + "..."
  );
  const prodRevenues = state.report2Products.map((p) => p.IngresosTotales);

  destroyChart("topProducts");
  const ctx2 = document.getElementById("chart-top-products").getContext("2d");
  state.charts.topProducts = new Chart(ctx2, {
    type: "bar",
    data: {
      labels: prodLabels,
      datasets: [
        {
          label: "Ingresos ($)",
          data: prodRevenues,
          backgroundColor: "rgba(0, 240, 255, 0.85)",
          borderRadius: 4,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: {
          grid: { color: "rgba(255, 255, 255, 0.05)" },
          ticks: { color: "#9CA3AF", callback: (val) => formatCurrency(val) },
        },
        y: {
          grid: { display: false },
          ticks: { color: "#9CA3AF" },
        },
      },
    },
  });

  // Tabla: Tabla de Catálogo Detallada (Nombres a español)
  elements.categoryTableBody.innerHTML = "";
  state.report2Categories.forEach((item) => {
    const avgPrice =
      item.VolumenTotal > 0 ? item.IngresosTotales / item.VolumenTotal : 0;
    const row = document.createElement("tr");
    row.innerHTML = `
            <td><strong>${item.Categoria}</strong></td>
            <td>${item.Subcategoria || "N/A"}</td>
            <td>${formatNumber(item.VolumenTotal)}</td>
            <td><strong>${formatCurrency(item.IngresosTotales)}</strong></td>
            <td>${formatCurrency(avgPrice)}</td>
        `;
    elements.categoryTableBody.appendChild(row);
  });
}

// ==========================================
// REPORTE 3: RENDERIZADO DE VENDEDORES Y CLIENTES
// ==========================================
function renderSalespersonsReport() {
  // 1. Renderizar la lista de tarjetas de Vendedores (Ranking)
  elements.salespersonList.innerHTML = "";

  // Ordenar vendedores por ingresos totales (Nombres a español)
  const repSummary = {};
  state.report3Salespersons.forEach((item) => {
    if (!repSummary[item.NombreVendedor]) {
      repSummary[item.NombreVendedor] = {
        revenue: 0,
        volume: 0,
        territories: new Set(),
      };
    }
    repSummary[item.NombreVendedor].revenue += item.IngresosTotales;
    repSummary[item.NombreVendedor].volume += item.VolumenTotal;
    repSummary[item.NombreVendedor].territories.add(item.Territorio);
  });

  const sortedReps = Object.keys(repSummary)
    .map((name) => ({
      name: name,
      revenue: repSummary[name].revenue,
      volume: repSummary[name].volume,
      territories: Array.from(repSummary[name].territories).join(", "),
    }))
    .sort((a, b) => b.revenue - a.revenue);

  // Encontrar los ingresos máximos para escalar la barra de progreso
  const maxRepRevenue = sortedReps.length > 0 ? sortedReps[0].revenue : 1;

  sortedReps.forEach((rep, index) => {
    const percentage = Math.round((rep.revenue / maxRepRevenue) * 100);
    const nameLetter = rep.name
      .replace("adventure-works\\", "")
      .substring(0, 2)
      .toUpperCase();
    const cleanName = rep.name;

    const card = document.createElement("div");
    card.className = "leaderboard-item";
    card.innerHTML = `
            <div class="rank-number">#${index + 1}</div>
            <div class="rep-avatar">${nameLetter}</div>
            <div class="rep-info">
                <h4>${cleanName}</h4>
                <span>Territorios: ${rep.territories}</span>
            </div>
            <div class="rep-progress">
                <div class="progress-label">
                    <span>Volumen: ${formatNumber(rep.volume)} u.</span>
                    <span>${percentage}%</span>
                </div>
                <div class="progress-bar-bg">
                    <div class="progress-bar-fill" style="width: ${percentage}%"></div>
                </div>
            </div>
            <div class="rep-value">
                <h5>${formatCurrency(rep.revenue)}</h5>
                <span>Ingresos</span>
            </div>
        `;
    elements.salespersonList.appendChild(card);
  });

  // 2. Renderizar Gráfico de Barras Apiladas (Vendedor y Territorio) - Nombres a español
  const reps = [
    ...new Set(state.report3Salespersons.map((item) => item.NombreVendedor)),
  ];
  const territories = [
    ...new Set(state.report3Salespersons.map((item) => item.Territorio)),
  ];

  // Agrupar ventas por vendedor y territorio
  const datasets = territories.map((territory, tIdx) => {
    const dataPoints = reps.map((rep) => {
      const match = state.report3Salespersons.find(
        (item) => item.NombreVendedor === rep && item.Territorio === territory
      );
      return match ? match.IngresosTotales : 0;
    });
    return {
      label: territory,
      data: dataPoints,
      backgroundColor:
        chartColors.gradients[tIdx % chartColors.gradients.length],
    };
  });

  destroyChart("salespersonTerritory");
  const ctx = document
    .getElementById("chart-salesperson-territory")
    .getContext("2d");
  state.charts.salespersonTerritory = new Chart(ctx, {
    type: "bar",
    data: {
      labels: reps,
      datasets: datasets,
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: {
          stacked: true,
          grid: { display: false },
          ticks: { color: "#9CA3AF" },
        },
        y: {
          stacked: true,
          grid: { color: "rgba(255, 255, 255, 0.05)" },
          ticks: { color: "#9CA3AF", callback: (val) => formatCurrency(val) },
        },
      },
      plugins: {
        legend: {
          position: "bottom",
          labels: { color: "#9CA3AF" },
        },
      },
    },
  });

  // 3. Renderizar la Tabla de los Top 15 Clientes (Nombres a español)
  elements.customerTableBody.innerHTML = "";
  state.report3Customers.forEach((cust, index) => {
    const badgeClass = cust.TipoCliente === "B2B" ? "badge-b2b" : "badge-b2c";
    const row = document.createElement("tr");
    row.innerHTML = `
            <td><strong>#${index + 1}</strong></td>
            <td>${cust.NombreCliente}</td>
            <td><span class="badge ${badgeClass}">${cust.TipoCliente}</span></td>
            <td>${cust.NombreEmpresa}</td>
            <td>${formatNumber(cust.VolumenTotal)}</td>
            <td><strong>${formatCurrency(cust.IngresosTotales)}</strong></td>
        `;
    elements.customerTableBody.appendChild(row);
  });
}
