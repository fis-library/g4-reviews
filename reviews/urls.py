from django.conf import settings
from django.urls import path

from reviews import views

urlpatterns = [
    path("reviews", views.ReviewListView.as_view(), name="review-list"),
    path("reviews/<str:review_id>", views.ReviewDetailView.as_view(), name="review-detail"),
    path("reviews/<str:review_id>/votes/me", views.MyVoteView.as_view(), name="review-my-vote"),
    path("reviews/<str:review_id>/reports", views.ReviewReportListView.as_view(), name="review-reports"),
    path(
        "reviews/<str:review_id>/revision-requests",
        views.RevisionRequestListView.as_view(),
        name="review-revision-requests",
    ),
    path("book-ratings", views.BookRatingListView.as_view(), name="book-rating-list"),
    path("book-ratings/<str:book_id>", views.BookRatingDetailView.as_view(), name="book-rating-detail"),
    path("review-stats/me", views.MyReviewStatsView.as_view(), name="review-stats-me"),
    path("review-exports", views.ReviewExportView.as_view(), name="review-exports"),
    path("admin/reviews", views.AdminReviewListView.as_view(), name="admin-review-list"),
    path("admin/reviews/<str:review_id>", views.AdminReviewDetailView.as_view(), name="admin-review-detail"),
]

if settings.ENABLE_DEV_ENDPOINTS:
    urlpatterns += [path("dev/events", views.DevEventView.as_view(), name="dev-events")]
