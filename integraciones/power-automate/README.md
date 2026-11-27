# Power Automate + Power BI

[← Integraciones](../README.md)

**Qué es.** El servicio de automatización de Microsoft 365. Con Power BI se usa de tres formas: un **botón dentro
del informe** que ejecuta un flujo con los datos filtrados, **actualizar** un modelo cuando ocurre algo, y
**reaccionar a alertas** de datos. No requiere programar ni registrar aplicaciones.

> Requiere cuenta de Microsoft 365 con Power Automate (las cuentas institucionales de la UNAL suelen incluirlo) y
> publicar el informe en el servicio de Power BI.

---

## 1. Botón de Power Automate dentro del informe

**Qué es.** Un objeto visual que, al hacer clic, envía a un flujo los datos que el usuario tiene filtrados.

**Paso a paso**
1. Power BI Desktop → **Insertar → Power Automate** (o el icono en Visualizaciones).
2. Arrastrar al visual los campos que el flujo necesita (por ejemplo `Clientes[Cliente]`, `Clientes[Correo]`, `[Ventas Totales]`).
3. En el visual: **… → Editar** → **Nuevo → Flujo de nube instantáneo**. El desencadenador es *Power BI button clicked*.
4. Agregar acciones, por ejemplo:
   - **Aplicar a cada uno** sobre *Datos de Power BI*.
   - Dentro: **Enviar correo electrónico (V2)** de Outlook con el cliente y sus ventas, o **Agregar fila a una tabla** de Excel en OneDrive.
5. **Guardar y aplicar**, publicar el informe y probar el botón en el servicio (en Desktop se prueba con Ctrl + clic).

**Cuándo no funciona**
- El flujo recibe como máximo **1.000 filas** de datos del visual.
- Si un campo no se arrastró al visual, el flujo no lo ve.
- Los usuarios que hacen clic necesitan permiso sobre el flujo (compartirlo o ejecutarlo con las credenciales del autor).

**Ejemplo de uso.** Botón "Enviar resumen a clientes en riesgo": con el segmentador del [RFM](../python/README.md#puerta-2--04_segmentacion_rfmpy) en *En riesgo*, el flujo envía un correo a cada cliente filtrado.

---

## 2. Actualizar el modelo cuando cambia un archivo

**Qué es.** Un flujo automatizado que lanza la actualización del modelo semántico cuando se modifica un archivo en SharePoint/OneDrive.

**Paso a paso**
1. [make.powerautomate.com](https://make.powerautomate.com) → **Crear → Flujo de nube automatizado**.
2. Desencadenador: **Cuando se crea o modifica un archivo (solo propiedades)** de SharePoint (carpeta donde llegan los datos).
3. Acción: **Power BI → Actualizar un conjunto de datos** (o *modelo semántico*), elegir área de trabajo y modelo.
4. Guardar.

**Cuándo no funciona**
- Con licencia Pro, máximo 8 actualizaciones por día; si el archivo cambia muchas veces, agregar una condición o un retraso.
- El modelo debe tener credenciales válidas en el servicio (y puerta de enlace si el origen es local).

---

## 3. Reaccionar a una alerta de datos

**Qué es.** Cuando una tarjeta o KPI de un panel cruza un umbral, se dispara un flujo.

**Paso a paso**
1. En el servicio, anclar una tarjeta (por ejemplo `[Cumplimiento %]`) a un **panel**.
2. En el icono **… → Administrar alertas** del mosaico, crear la alerta (por ejemplo, por debajo de 0,9).
3. En Power Automate: desencadenador **Power BI → Cuando se desencadena una alerta basada en datos**, elegir la alerta.
4. Acción: publicar en Teams o enviar un correo al equipo.

**Cuándo no funciona.** Las alertas solo existen en mosaicos de **paneles** (tarjetas, KPI, medidores), no directamente en páginas de informe.

## Fuentes

- Microsoft Learn - [Objeto visual de Power Automate para Power BI](https://learn.microsoft.com/es-es/power-bi/create-reports/power-bi-automate-visual)
- Microsoft Learn - [Actualizar un modelo semántico con Power Automate](https://learn.microsoft.com/es-es/power-bi/connect-data/refresh-power-automate)
