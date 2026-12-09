"""El esqueleto expone todas las rutas del documento, con auth y permisos ya aplicados."""

from django.test import TestCase

USER = {"HTTP_AUTHORIZATION": "Bearer dummy-u_123"}
ADMIN = {"HTTP_X_ROLE": "admin"}

# (método, ruta, ¿requiere token?, ¿requiere admin?)
ROUTES = [
    ("get", "/api/v1/reviews", False, False),
    ("post", "/api/v1/reviews", True, False),
    ("get", "/api/v1/reviews/rv_001", False, False),
    ("patch", "/api/v1/reviews/rv_001", True, False),
    ("delete", "/api/v1/reviews/rv_001", True, False),
    ("put", "/api/v1/reviews/rv_001/votes/me", True, False),
    ("delete", "/api/v1/reviews/rv_001/votes/me", True, False),
    ("post", "/api/v1/reviews/rv_001/reports", True, False),
    ("post", "/api/v1/reviews/rv_001/revision-requests", True, False),
    ("get", "/api/v1/book-ratings?bookIds=bk_0001,bk_0002", False, False),
    ("get", "/api/v1/book-ratings/bk_0001", False, False),
    ("get", "/api/v1/review-stats/me", True, False),
    ("get", "/api/v1/review-exports?format=csv", True, False),
    ("get", "/api/v1/admin/reviews", False, True),
    ("patch", "/api/v1/admin/reviews/rv_001", False, True),
    ("post", "/api/v1/dev/events", False, False),
]


class RouteTests(TestCase):
    def call(self, method, path, **headers):
        return getattr(self.client, method)(path, data={}, content_type="application/json", **headers)

    def test_all_routes_are_stubs(self):
        for method, path, _, needs_admin in ROUTES:
            with self.subTest(method=method, path=path):
                response = self.call(method, path, **USER, **(ADMIN if needs_admin else {}))
                self.assertEqual(response.status_code, 501, response.content)
                self.assertEqual(response.json()["code"], "NOT_IMPLEMENTED")

    def test_user_routes_require_token(self):
        for method, path, needs_user, _ in ROUTES:
            if not needs_user:
                continue
            with self.subTest(method=method, path=path):
                response = self.call(method, path)
                self.assertEqual(response.status_code, 401)
                self.assertEqual(response.json()["code"], "UNAUTHENTICATED")

    def test_admin_routes_require_role(self):
        for method, path, _, needs_admin in ROUTES:
            if not needs_admin:
                continue
            for headers in ({}, USER):
                with self.subTest(method=method, path=path, token=bool(headers)):
                    response = self.call(method, path, **headers)
                    self.assertEqual(response.status_code, 403)
                    self.assertEqual(response.json()["code"], "FORBIDDEN")

    def test_invalid_token(self):
        response = self.client.get("/api/v1/review-stats/me", HTTP_AUTHORIZATION="Bearer nope")
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json()["code"], "UNAUTHENTICATED")

    def test_method_not_allowed(self):
        response = self.client.put("/api/v1/reviews", **USER)
        self.assertEqual(response.status_code, 405)
        self.assertEqual(response.json()["code"], "METHOD_NOT_ALLOWED")
