"""
Vistas del micro de Reseñas. Todas son stubs (501) salvo la autenticación y los permisos,
que ya se aplican. Ver «Endpoints de la API» en el documento de requisitos.
"""

from common.stubs import stub
from common.views import AdminAPIView, BaseAPIView, InternalAPIView

TAG = "Reseñas"


class ReviewListView(BaseAPIView):
    """/reviews"""

    public_methods = {"GET"}
    get = stub(TAG, "Lista reseñas con filtros y orden", "FREQ-004, FREQ-006")
    post = stub(TAG, "Crea una reseña", "FREQ-001")


class ReviewDetailView(BaseAPIView):
    """/reviews/{reviewId}"""

    public_methods = {"GET"}
    get = stub(TAG, "Detalle de una reseña", "FREQ-005")
    patch = stub(TAG, "Edita mi reseña", "FREQ-002")
    delete = stub(TAG, "Borra mi reseña", "FREQ-003")


class MyVoteView(BaseAPIView):
    """/reviews/{reviewId}/votes/me"""

    put = stub(TAG, "Vota útil o no útil", "FREQ-009")
    delete = stub(TAG, "Quita mi voto", "FREQ-009")


class ReviewReportListView(BaseAPIView):
    """/reviews/{reviewId}/reports"""

    post = stub(TAG, "Reporta una reseña", "FREQ-010")


class RevisionRequestListView(BaseAPIView):
    """/reviews/{reviewId}/revision-requests"""

    post = stub(TAG, "El autor pide revisión de una reseña oculta", "FREQ-010")


class BookRatingListView(BaseAPIView):
    """/book-ratings?bookIds=a,b,c"""

    public_methods = {"GET"}
    get = stub("Valoraciones", "Medias en bloque", "FREQ-007")


class BookRatingDetailView(BaseAPIView):
    """/book-ratings/{bookId}"""

    public_methods = {"GET"}
    get = stub("Valoraciones", "Media, distribución y valoración externa", "FREQ-007, FREQ-008")


class MyReviewStatsView(BaseAPIView):
    """/review-stats/me"""

    get = stub(TAG, "Resumen de «Mis reseñas» y uso del mes", "FREQ-006")


class ReviewExportView(BaseAPIView):
    """/review-exports?format=csv|json"""

    get = stub(TAG, "Exporta mis reseñas (CSV o JSON)", "FREQ-012, PREQ-003")


class AdminReviewListView(AdminAPIView):
    """/admin/reviews"""

    get = stub("Moderación", "Cola de moderación", "FREQ-013")


class AdminReviewDetailView(AdminAPIView):
    """/admin/reviews/{reviewId}"""

    patch = stub("Moderación", "Cambia el estado de una reseña", "FREQ-013")


class DevEventView(InternalAPIView):
    """/dev/events (solo dummy): progress.completed, user.deleted, catalog.book.deleted"""

    post = stub("Interna", "Simula un evento entrante", "FREQ-011, FREQ-014")
