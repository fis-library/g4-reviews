"""
Lógica de negocio del micro de Reseñas (las vistas solo traducen HTTP). Pendiente de implementar.

- Crear / editar / borrar reseñas con límite mensual del plan (PREQ-001) y eventos
  review.created / review.updated / review.deleted.
- Votos idempotentes y recálculo de contadores; evento review.liked.
- Reportes y ocultado automático al llegar a ``settings.REPORT_HIDE_THRESHOLD``; evento review.hidden.
- Cálculo de la valoración media y distribución (FREQ-007) y valoración externa (FREQ-008).
- Handlers de eventos entrantes: progress.completed, user.deleted, catalog.book.deleted.
"""
