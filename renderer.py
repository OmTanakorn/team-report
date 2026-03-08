"""
renderer.py — Jinja2 template → WeasyPrint → PDF
"""

from datetime import date
from pathlib import Path
from typing import Any

import weasyprint
from jinja2 import Environment, FileSystemLoader, select_autoescape

TEMPLATE_DIR = Path(__file__).parent
TEMPLATE_FILE = "template.html"


def render_pdf(
    parsed_data: list[dict[str, Any]],
    output_path: str = "report.pdf",
    today: date | None = None,
    projects: list[dict[str, Any]] | None = None,
) -> Path:
    """Render parsed message data to a PDF file."""
    if today is None:
        today = date.today()

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=select_autoescape(["html"]),
    )
    template = env.get_template(TEMPLATE_FILE)
    html = template.render(reports=parsed_data, date=today, projects=projects or [])

    output = Path(output_path)
    weasyprint.HTML(string=html, base_url=str(TEMPLATE_DIR)).write_pdf(str(output))

    return output
