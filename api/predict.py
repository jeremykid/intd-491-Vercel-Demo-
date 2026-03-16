from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler

from api.inference import predict_image


def parse_image(payload: object) -> list[list[float]]:
    if not isinstance(payload, dict):
        raise ValueError("Request body must be a JSON object.")

    image = payload.get("image")

    if not isinstance(image, list) or len(image) != 28:
        raise ValueError("Request must include an image field with 28 rows.")

    normalized: list[list[float]] = []

    for row in image:
        if not isinstance(row, list) or len(row) != 28:
            raise ValueError("Each image row must contain 28 numeric values.")

        normalized_row: list[float] = []

        for value in row:
            if not isinstance(value, (int, float)):
                raise ValueError("Image values must be numeric.")

            numeric = float(value)

            if numeric < 0 or numeric > 1:
                raise ValueError("Image values must be normalized between 0 and 1.")

            normalized_row.append(numeric)

        normalized.append(normalized_row)

    return normalized


def build_prediction_response(body: bytes) -> tuple[int, dict[str, object]]:
    try:
        payload = json.loads(body.decode("utf-8"))
    except json.JSONDecodeError:
        return 400, {"error": "Request body must be valid JSON."}

    try:
        image = parse_image(payload)
        predicted_digit, probabilities = predict_image(image)
    except ValueError as error:
        return 400, {"error": str(error)}

    return 200, {
        "predicted_digit": predicted_digit,
        "probabilities": probabilities,
    }


class handler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict[str, object]) -> None:
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def do_OPTIONS(self) -> None:  # noqa: N802
        self._send_json(200, {"ok": True})

    def do_POST(self) -> None:  # noqa: N802
        content_length = int(self.headers.get("Content-Length", "0"))
        status_code, payload = build_prediction_response(self.rfile.read(content_length))
        self._send_json(status_code, payload)

    def do_GET(self) -> None:  # noqa: N802
        self._send_json(405, {"error": "Use POST /api/predict with an image payload."})

