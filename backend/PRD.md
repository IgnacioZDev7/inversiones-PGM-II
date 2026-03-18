# 📊 Product Requirements Document (PRD)
## Proyecto: Sistema de Análisis Financiero Automatizado

---

## 🎯 Objetivo

Construir un sistema que permita:

1. Descargar estados financieros en PDF desde la web
2. Convertirlos a datos estructurados
3. Limpiar y procesar los datos
4. Almacenar en base de datos (Supabase/PostgreSQL)
5. Exponer datos mediante API (Django)
6. Visualizar en frontend (React)

---

## 🧱 Arquitectura

Pipeline:

SCRAPER → PROCESSING → DATABASE → API → FRONTEND

---

## ⚙️ Componentes

### 1. Scraper
Ubicación: `apps/scraper/`

Responsabilidades:
- Descargar PDFs
- Guardar metadata en base de datos

Referencia:
- scripts_legacy/descargar.py

---

### 2. Processing
Ubicación: `processing/`

Responsabilidades:
- Convertir PDF a CSV
- Limpiar datos

Referencia:
- scripts_legacy/convertir_csv.py
- scripts_legacy/limpiar.py

---

### 3. Data Layer

Base de datos: Supabase PostgreSQL

Modelos:
- Documento
- DatosFinancieros (pendiente)

---

### 4. Analytics

Responsabilidades:
- Generar datos agregados
- NO generar gráficas en backend

Referencia:
- scripts_legacy/graficas.py

---

### 5. API (Django)

Responsabilidades:
- Exponer datos al frontend
- Endpoints REST

---

### 6. Frontend

Responsabilidades:
- Visualización (gráficas)
- Dashboard

---

## 🚫 Restricciones

- NO usar CSV en producción
- NO generar gráficos en backend
- NO depender de archivos locales

---

## ✅ Estado actual

✔ Script de descarga funcional  
✔ Script de conversión funcional  
✔ Script de limpieza funcional  
✔ Script de gráficas funcional  

---

## 🔜 Próximos pasos

1. Integrar scraper en Django (en progreso)
2. Integrar procesamiento
3. Crear modelo DatosFinancieros
4. Exponer API
5. Integrar frontend

---

## 🤖 Notas para agentes (Antigravity)

- Usar estructura modular
- Reutilizar lógica de scripts_legacy
- Priorizar almacenamiento en BD
- Evitar lógica basada en archivos