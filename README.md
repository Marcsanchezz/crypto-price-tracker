### 2️⃣ Proyecto 2: `crypto-price-tracker`


# 📈 Crypto & Market Price Tracker

Un rastreador de precios de mercado en tiempo real construido en Python. Consume la API pública de CoinGecko para obtener valores en tiempo real, variaciones porcentuales en las últimas 24 horas y tasas de cambio en múltiplos de divisas (EUR/USD).

## 🚀 Características
- **Consumo de API REST:** Peticiones HTTP eficientes con manejo de errores y tiempos de espera (*timeouts*).
- **Procesamiento de JSON:** Estructuración de datos dinámicos devueltos por servicios web.
- **Interfaz CLI Limpia:** Salida formateada con indicadores visuales de tendencia (subidas/bajadas).
- **Seguro y Aislado:** No requiere claves de API privadas ni expone información del entorno local.

## 🎛️ Parámetros y Personalización
El script permite adaptar la consulta modificando las siguientes variables en `main.py`:
- `monedas`: Lista de criptoactivos a rastrear (ej. `['bitcoin', 'ethereum', 'solana', 'cardano']`).
- `vs_currencies`: Divisas de conversión (ej. `'eur,usd'` o `'gbp,jpy'`).
- `timeout`: Tiempo límite en segundos para la respuesta HTTP de la API (por defecto `10`).

## 💻 Uso e Instalación

1. Instalar dependencias:
   ```bash
   python -m pip install requests