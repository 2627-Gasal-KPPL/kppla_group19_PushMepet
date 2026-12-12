"""Kru PlotION: pemilihan kode kru, daftar kru, dan penambahan kru (R1, R3, R4).

Modul ini juga memuat fungsi bantu input dan tabel yang dipakai stories.py.
"""

from functools import partial

from storage import ROLES, save_data

EMPTY_FIELD_ERROR = "Isian tidak boleh kosong"


def normalize_code(text):
    """Kode kru selalu dibandingkan dan disimpan dengan strip().upper()."""
    return text.strip().upper()


def find_crew(store, code, role=None):
    """Mencari kru berdasarkan kode (dan role jika ada), atau None jika tidak ada."""
    for crew in store["kru"]:
        if crew["kode"] == code and (role is None or crew["role"] == role):
            return crew
    return None


def ask(prompt, convert):
    """Menanyakan prompt sampai convert(teks) tidak melempar ValueError.

    Pesan dari ValueError ditampilkan sebagai pesan kesalahan, lalu pertanyaan diulang.
    """
    while True:
        try:
            return convert(input(prompt).strip())
        except ValueError as error:
            print(error)


def print_table(headers, rows):
    """Mencetak tabel teks dengan lebar kolom mengikuti isi."""
    widths = [max(len(str(cell)) for cell in column) for column in zip(headers, *rows)]

    def format_line(cells):
        padded = (str(cell).ljust(width) for cell, width in zip(cells, widths))
        return "  ".join(padded).rstrip()

    print(format_line(headers))
    print("  ".join("-" * width for width in widths))
    for row in rows:
        print(format_line(row))


def _to_required(text):
    if not text:
        raise ValueError(EMPTY_FIELD_ERROR)
    return text


def _to_registered_crew(store, text):
    code = normalize_code(text)
    if not code:
        raise ValueError("Kode kru tidak boleh kosong")
    crew = find_crew(store, code)
    if crew is None:
        raise ValueError("Kode kru tidak ditemukan")
    return crew


def _to_new_code(store, text):
    code = normalize_code(_to_required(text))
    if find_crew(store, code) is not None:
        raise ValueError("Kode kru sudah dipakai")
    return code


def _to_role(text):
    role = _to_required(text).lower()
    if role not in ROLES:
        raise ValueError("Role tidak valid")
    return role


def choose_crew_code(store):
    """UC01: meminta kode kru sampai terdaftar, lalu mengembalikan data kru tersebut."""
    return ask("Kode kru: ", partial(_to_registered_crew, store))


def add_crew(store):
    """UC06: menambah kru baru. Setiap isian yang salah diminta ulang."""
    crew = {
        "kode": ask("Kode kru: ", partial(_to_new_code, store)),
        "nama": ask("Nama: ", _to_required),
        "role": ask(f"Role ({'/'.join(ROLES)}): ", _to_role),
        "telepon": ask("Telepon: ", _to_required),
    }
    store["kru"].append(crew)
    if not save_data(store):
        store["kru"].pop()
        return
    print(f"Kru ditambahkan: {crew['kode']} - {crew['nama']} ({crew['role']})")


def list_crew(store):
    """UC05: menampilkan semua kru beserta nomor telepon."""
    if not store["kru"]:
        print("Belum ada kru")
        return
    rows = [
        (crew["kode"], crew["nama"], crew["role"], crew["telepon"])
        for crew in store["kru"]
    ]
    print_table(("Kode", "Nama", "Role", "Telepon"), rows)
