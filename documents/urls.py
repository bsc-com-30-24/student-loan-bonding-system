
from django.urls import path

from . import views
from .api_views import (
    AdminDocumentListAPIView,
    AdminDocumentPreviewAPIView,
    DocumentDownloadAPIView,
    DocumentVerificationAPIView,
    StudentDocumentCreateAPIView,
    StudentDocumentUpdateDeleteAPIView,
    StudentNotificationListAPIView,
    StudentNotificationMarkReadAPIView,
)

urlpatterns = [
    path(
        "documents/submit/",
        views.submit_document,
        name="submit_document",
    ),

    path(
        "api/my-documents/",
        StudentDocumentCreateAPIView.as_view(),
        name="student_documents_api",
    ),
    path(
        "api/my-documents/<int:pk>/",
        StudentDocumentUpdateDeleteAPIView.as_view(),
        name="student_document_update_delete_api",
    ),
    path(
        "api/my-notifications/",
        StudentNotificationListAPIView.as_view(),
        name="student_notifications_api",
    ),
    path(
        "api/my-notifications/<int:pk>/read/",
        StudentNotificationMarkReadAPIView.as_view(),
        name="student_notification_read_api",
    ),

    path(
        "api/<int:pk>/download/",
        DocumentDownloadAPIView.as_view(),
        name="document_download_api",
    ),

    path(
        "api/admin/documents/",
        AdminDocumentListAPIView.as_view(),
        name="admin_documents_api",
    ),
    path(
        "api/admin/documents/<int:pk>/preview/",
        AdminDocumentPreviewAPIView.as_view(),
        name="admin_document_preview_api",
    ),
    path(
        "api/admin/documents/<int:pk>/verify/",
        DocumentVerificationAPIView.as_view(),
        name="document_verification_api",
    ),
]
