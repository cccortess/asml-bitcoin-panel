# Panel ASML + Bitcoin

Página sencilla para seguir el precio de ASML y de Bitcoin:
precio actual, subida o bajada del día en valor y en porcentaje,
y hora del último dato.

Proyecto personal de aprendizaje, creado con ayuda de Rosco.

## Cómo funciona

- **Bitcoin**: precio en directo desde la API gratuita de CoinGecko,
  en dólares y euros, con la variación de las últimas 24 horas.
  Se actualiza solo cada minuto.
- **ASML**: Yahoo Finance no permite leer sus datos desde una página
  web (bloqueo CORS), así que de momento se muestra el último cierre
  conocido, guardado en `index.html` en la constante `ASML_ULTIMO`.

## Cómo verlo

Abre `index.html` en el navegador. Si el repositorio tiene GitHub Pages
activado, también se puede ver en la dirección de GitHub Pages del repo.

## Ideas para seguir

- [ ] Una GitHub Action programada que actualice el dato de ASML sola
      (por ejemplo a las 08:00 y a las 21:00, como los informes diarios).
- [ ] Histórico corto de los informes de las 08:00 y las 21:00.
- [ ] Gráfico de los últimos días.
- [ ] Alertas cuando ASML o Bitcoin se muevan más de un % en un día.
