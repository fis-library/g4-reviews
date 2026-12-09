"""
Modelos del micro de Reseñas (colecciones de MongoDB). Pendiente de implementar.

- IREQ-001 ``Review``: bookId, userId, alias, rating (1-5), title, text, language,
  containsSpoilers, verifiedReader, status (PUBLISHED / HIDDEN / DELETED), helpfulCount,
  notHelpfulCount, reportCount, createdAt, updatedAt. Restricción única (userId, bookId).
- IREQ-002 ``Vote``: review, userId, helpful (sí/no), createdAt. Único por (review, userId).
- IREQ-003 ``Report``: review, userId, reason (SPOILER / OFFENSIVE / SPAM / OTHER), comment,
  createdAt. Único por (review, userId).
- ``RevisionRequest``: el autor pide revisar una reseña oculta (FREQ-010).
- ``CompletedReading``: copia de ``progress.completed`` para «Lector verificado» (FREQ-011).
- IREQ-004 (resumen de valoración) es una vista calculada a partir de ``Review``.
"""
