"""Audit canonical Products packages without mutating them."""

from pathlib import Path
import re

from I_Input.products.load import ProductSourceError, load_products


FORBIDDEN = ("c:\\users", "d:\\agent", "token=", "password=", "pipeline-run-log", ".db")


def private_content(path: Path) -> bool:
    raw = path.read_bytes()
    data = raw.lower()
    if path.suffix.lower() == ".db" or b"sqlite format 3\0" in data:
        return True
    if any(t.encode() in data for t in FORBIDDEN if t != ".db"):
        return True
    # Only recognize database filenames inside compressed image/video payloads.
    # Short arbitrary bit patterns also occur in valid JPEG and H.264 streams.
    def database_ref(payload):
        return re.search(rb"(?:[a-z0-9_/-]\.db(?=$|[\x00\t\r\n /\\'\x22?#;:,])|[a-z0-9_-]{3,}\.db\b)", payload)

    if path.suffix.lower() in (".jpg", ".jpeg") and raw.startswith(b"\xff\xd8"):
        header, marker, body = data.partition(b"\xff\xda")
        return not marker or b".db" in header or bool(database_ref(body))
    if path.suffix.lower() != ".mp4" or data[4:8] != b"ftyp":
        return b".db" in data
    # In encoded video, .dbN is not a file extension. Keep strict metadata checks.
    pos = 0
    while pos < len(data):
        size = int.from_bytes(raw[pos:pos+4], "big")
        if size < 8 or pos + size > len(data):
            return True
        box = data[pos:pos+size]
        if box[4:8] == b"mdat":
            if database_ref(box):
                return True
        elif b".db" in box:
            return True
        pos += size
    return False


def validate_products(root: Path) -> list[str]:
    try: payload = load_products(root)
    except ProductSourceError as exc: return [str(exc)]
    failures=[]
    for product in payload["products"]:
        package=root/"D_Data/products"/product["source"]
        assets = [product["demo"], product["case_study"], "case-study/case-study.json"]
        if "film" in product:
            assets.extend([product["film"], product["poster"]])
        for relative in assets:
            if not (package/relative).is_file() or not (package/relative).stat().st_size: failures.append(f"{product['id']}: missing {relative}")
        if package.exists():
            for path in package.rglob("*"):
                if path.is_file():
                    if private_content(path): failures.append(f"{product['id']}: private content in {path.name}")
    return failures
