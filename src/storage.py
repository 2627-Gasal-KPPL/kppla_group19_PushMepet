"""Penyimpanan PlotION: lokasi file, memuat, memvalidasi, dan menyimpan JSON (R13)."""

import contextlib
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Root project ada satu tingkat di atas src/, sehingga lokasi file tidak
# bergantung pada folder tempat aplikasi dijalankan.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "plotion.json"

ROLE_COORDINATOR = "koordinator"
ROLE_REPORTER = "reporter"
ROLE_EDITOR = "redaktur"
ROLES = (ROLE_COORDINATOR, ROLE_REPORTER, ROLE_EDITOR)

STATUS_ASSIGNED = "Assigned"
STATUSES = (STATUS_ASSIGNED, "Writing", "Editing", "Published")

STORE_KEYS = ("next_nomor_liputan", "kru", "liputan")
CREW_FIELDS = ("kode", "nama", "role", "telepon")
STORY_FIELDS = (
    "judul",
    "reporter",
    "redaktur",
    "tanggal_liputan",
    "deadline_publish",
    "status",
)

FIRST_STORY_NUMBER = 1
DATE_HINT = "YYYY-MM-DD"
DATE_FORMAT = "%Y-%m-%d"
JSON_INDENT = 2
EXIT_FAILURE = 1

SAVE_ERROR = "Gagal menyimpan data. Perubahan tidak tersimpan"
INITIAL_SAVE_ERROR = "Gagal menyimpan data awal. Aplikasi dihentikan"
EMPTY_FILE_NOTICE = "File data kosong. Data awal dibuat dengan satu koordinator bawaan"
CORRUPT_FILE_ERROR = (
    "File data rusak atau bukan JSON yang valid. "
    "Perbaiki atau pindahkan file, lalu jalankan ulang"
)


def default_data():
    """Data awal: satu koordinator bawaan dan belum ada liputan."""
    coordinator = {
        "kode": "K01",
        "nama": "Koordinator Contoh",
        "role": ROLE_COORDINATOR,
        "telepon": "081200000001",
    }
    return {
        "next_nomor_liputan": FIRST_STORY_NUMBER,
        "kru": [coordinator],
        "liputan": [],
    }


def parse_date(text):
    """Mengubah teks YYYY-MM-DD menjadi date, atau None jika bukan tanggal kalender."""
    # strptime menerima "2026-1-5", sedangkan formatnya harus tepat 10 karakter.
    if len(text) != len(DATE_HINT):
        return None
    try:
        return datetime.strptime(text, DATE_FORMAT).date()
    except ValueError:
        return None


def _is_int(value):
    """Boolean adalah subclass int di Python, tetapi bukan nomor yang valid."""
    return isinstance(value, int) and not isinstance(value, bool)


def _has_string_fields(item, fields):
    return all(isinstance(item.get(field), str) for field in fields)


def _is_valid_crew(crew):
    return (
        isinstance(crew, dict)
        and _has_string_fields(crew, CREW_FIELDS)
        and crew["role"] in ROLES
    )


def _is_valid_story(story):
    if not isinstance(story, dict) or not _is_int(story.get("nomor")):
        return False
    if not _has_string_fields(story, STORY_FIELDS):
        return False
    return (
        parse_date(story["tanggal_liputan"]) is not None
        and parse_date(story["deadline_publish"]) is not None
        and story["status"] in STATUSES
    )


def _is_valid_counter(next_number, stories):
    """Penghitung harus lebih besar dari semua nomor liputan (nomor tidak terulang)."""
    return (
        _is_int(next_number)
        and next_number >= FIRST_STORY_NUMBER
        and all(next_number > story["nomor"] for story in stories)
    )


def is_valid_data(store):
    """Memeriksa field, tipe data, dan penghitung nomor liputan (lihat 04_design.md)."""
    if not isinstance(store, dict) or not all(key in store for key in STORE_KEYS):
        return False
    crew_list, stories = store["kru"], store["liputan"]
    if not isinstance(crew_list, list) or not isinstance(stories, list):
        return False
    return (
        all(_is_valid_crew(crew) for crew in crew_list)
        and all(_is_valid_story(story) for story in stories)
        and _is_valid_counter(store["next_nomor_liputan"], stories)
    )


def save_data(store, error_message=SAVE_ERROR):
    """Menyimpan data lewat file sementara. Mengembalikan True jika berhasil."""
    temp_file = DATA_FILE.with_name(DATA_FILE.name + ".tmp")
    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(temp_file, "w", encoding="utf-8") as handle:
            json.dump(store, handle, ensure_ascii=False, indent=JSON_INDENT)
        os.replace(temp_file, DATA_FILE)
        return True
    except OSError:
        with contextlib.suppress(OSError):
            temp_file.unlink()
        print(error_message)
        return False


def _create_initial_data():
    store = default_data()
    if not save_data(store, INITIAL_SAVE_ERROR):
        sys.exit(EXIT_FAILURE)
    return store


def _stop_because_corrupt():
    """File yang tidak valid tidak ditimpa, supaya pengguna dapat memperbaikinya."""
    print(CORRUPT_FILE_ERROR)
    sys.exit(EXIT_FAILURE)


def _read_store(text):
    try:
        store = json.loads(text)
    except ValueError:
        _stop_because_corrupt()
    if not is_valid_data(store):
        _stop_because_corrupt()
    return store


def load_data():
    """Memuat data sesuai aturan penanganan file di 04_design.md."""
    if not DATA_FILE.exists():
        return _create_initial_data()
    try:
        text = DATA_FILE.read_text(encoding="utf-8")
    except (OSError, ValueError):
        _stop_because_corrupt()
    if not text.strip():
        print(EMPTY_FILE_NOTICE)
        return _create_initial_data()
    return _read_store(text)
