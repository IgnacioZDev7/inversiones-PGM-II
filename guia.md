# 📊 Proyecto: Sistema Inteligente de Análisis y Simulación de Inversiones

---

## 🧱 1. Tecnologías Utilizadas

### Frontend

* React (Vite)
* TailAdmin (UI base)
* TailwindCSS
* Axios
* Recharts / Chart.js (gráficos)

### Backend

* Python
* Django
* Django REST Framework

### Base de Datos

* PostgreSQL (Supabase)

### Inteligencia Artificial

* Scikit-learn
* Pandas
* NumPy

---

## 🏗️ 2. Arquitectura del Sistema

El sistema sigue una arquitectura **Cliente-Servidor** con API REST.

### Estructura:

Frontend (React)
→ Axios
→ Backend (Django API)
→ Lógica de negocio
→ Base de datos (Supabase)

### Tipo de arquitectura:

Arquitectura por capas:

1. Presentación → React + Views Django
2. Lógica de negocio → Services
3. Acceso a datos → Models

---

## 📁 3. Estructura del Proyecto

```
inversiones/
├── frontend/
├── backend/
├── docs/
```

### Backend

```
backend/
├── apps/
│   ├── users/
│   ├── investments/
│   ├── ai/
│
├── core/
├── manage.py
```

### Frontend

```
frontend/
├── src/
│   ├── pages/
│   ├── components/
│   ├── layouts/
│   ├── services/
```

---

## 🔗 4. Conexiones del Sistema

* React se conecta a Django mediante Axios
* Django expone endpoints REST
* Django se conecta a PostgreSQL (Supabase)
* IA integrada en backend

---

## 🧠 5. Lógica del Proyecto

### Funcionalidades principales:

* Registro/Login de usuarios
* Dashboard interactivo
* Simulación de inversiones
* Visualización gráfica
* Predicción de inversiones (IA)
* Recomendaciones automáticas

### Flujo:

Usuario → Frontend → API → Backend → IA/DB → Respuesta → UI

---

## 🛠️ 6. Tareas Pendientes (Backlog)

### 🔹 Sprint 1: Cimientos

* [ ] Configurar backend Django
* [ ] Crear proyecto y apps
* [ ] Configurar conexión con Supabase
* [ ] Crear endpoint base `/api/test/`
* [ ] Integrar TailAdmin

### 🔹 Sprint 2: ETL y Datos

* [ ] Implementar autenticación
* [ ] Modelos de usuario
* [ ] Parser PDF/CSV

### 🔹 Sprint 3: Dashboard

* [ ] Crear dashboard React
* [ ] Integrar gráficos

### 🔹 Sprint 4: Gráficos

* [ ] Canvas / Animaciones
* [ ] Simulador gráfico

### 🔹 Sprint 5: IA

* [ ] Modelo predictivo
* [ ] Integración IA backend

### 🔹 Sprint 6: Pulido

* [ ] Optimización
* [ ] UI/UX
* [ ] Seguridad

---

## 📅 7. Cronograma de Desarrollo

| Fecha de Entrega | Hito / Sprint                     | Entregables Clave                                                                             |
| ---------------- | --------------------------------- | --------------------------------------------------------------------------------------------- |
| 18 de Marzo      | Sprint 1: Cimientos               | Propuesta oficial, Setup de Django/React, y el Scraper base para descargar PDFs de la BBV     |
| 01 de Abril      | Sprint 2: ETL y Datos             | Parser de PDF a CSV/Base de datos. Implementación de Autenticación (Login funcional)          |
| 15 de Abril      | Sprint 3: Dashboard Base          | Creación del Dashboard interactivo con los primeros Gráficos Reactivos (Componente Gráfico 1) |
| 29 de Abril      | Sprint 4: Gráficos y Multimedia   | Implementación de Canvas (Heatmap) y Notificaciones de Audio (Multimedia 1)                   |
| 13 de Mayo       | Sprint 5: Inteligencia Artificial | Integración del modelo de Predicción en el Backend (IA 1) y tutoriales interactivos           |
| 27 de Mayo       | Sprint 6: IA Avanzada y Pulido    | Análisis interpretativo de datos con IA (IA 2) y animaciones por estados                      |
| 10 de Junio      | Entrega Final (Hito 4/5)          | Sistema completo, responsive, documentación técnica y video interactivo del flujo             |

---

---

## ⚠️ 8. Riesgos

* Complejidad técnica
* Integración IA
* Uso de nuevas librerías

---

## 🎯 9. Objetivo

Desarrollar un sistema web interactivo con visualización gráfica e inteligencia artificial para el análisis de inversiones.

---

## 🚀 10. Estado Actual

* TailAdmin instalado
* Estructura inicial creada

---

## 📌 11. Próximos Pasos Inmediatos

1. Crear backend Django
2. Crear apps (users, investments, ai)
3. Configurar API REST
4. Probar conexión React ↔ Django

---

## 💡 Notas

* Mantener arquitectura por capas
* No mezclar lógica en frontend
* Usar Git desde el inicio

---
