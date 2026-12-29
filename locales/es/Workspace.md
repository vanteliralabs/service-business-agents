# Espacio de trabajo privado

Separe por empresa las instrucciones aprobadas, fichas privadas, pruebas ficticias, registros reales y borradores. Restrinja el acceso a lo necesario. No guarde información de clientes, contraseñas ni plantillas cumplimentadas en el repositorio público. Si ya existe un sistema de referencia, conserve sus ID en vez de copiar sus datos.

- Functions.csv y Agent-register.csv · Funciones, fuentes, versiones, horarios y suplentes.
- Jobs.csv · Un registro por encargo, etapa, aceptación y responsable.
- Work-and-billing.csv · Una fila por trabajo o período. Relacione los pagos con las facturas.
- Open-items.csv · Mantenga un solo pendiente por ID hasta el cierre con evidencia.
- Run-log.csv · Registre entradas, resultados, tiempo total y comparación manual.
- Decision-log.csv · Conserve decisión, versión anterior, pruebas y fecha de revisión.

Antes de cada revisión compruebe permisos, cobertura y última ejecución. Si falla, suspenda el paso afectado, avise al responsable y vuelva al método manual. Pruebe la corrección con el caso original y otro conflictivo antes de reanudar.
