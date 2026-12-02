Origen Git: QA.md · líneas 185–191
Commit: d6e4b02ee8235702a91c7a6ce17a5324719eb01d

### Q-027 — ¿El modelo debe interpretar el diseño final para generar el HTML?

- **Estado:** Acordada.
- **Respuesta:** No como paso de reconstrucción. La IA, las acciones manuales y el inspector modificarán el mismo documento JSON tipado. El renderer mostrará ese documento como HTML durante toda la edición y el exportador empaquetará exactamente ese mismo estado cuando el usuario lo solicite.
- **Rol de la IA:** generar la composición inicial, proponer operaciones semánticas y, opcionalmente, revisar problemas como desbordes o contraste. No deberá deducir al final posiciones y estilos desde una captura o DOM libre.
- **Motivo:** la reinterpretación final sería no determinista y podría mover elementos, perder datos de gráficos, cambiar animaciones o introducir HTML inseguro. Una compilación determinista permite undo/redo, colaboración, versionado, pruebas y fidelidad entre canvas, presentación y exportación.
- **Control del usuario:** la previsualización HTML interna se actualizará mientras edita, pero no se creará una descarga, publicación ni versión exportada automáticamente. El usuario podrá continuar modificando cuanto quiera y decidirá explícitamente cuándo ejecutar `Exportar HTML`.
