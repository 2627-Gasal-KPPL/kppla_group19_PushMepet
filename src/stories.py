"""Liputan PlotION: menambah dan melihat liputan (R5, R6)."""

from functools import partial

from crew import ask, find_crew, normalize_code, print_table
from storage import (
    DATE_HINT,
    ROLE_COORDINATOR,
    ROLE_EDITOR,
    ROLE_REPORTER,
    STATUS_ASSIGNED,
    parse_date,
    save_data,
)

INVALID_DATE_ERROR = f"Tanggal tidak valid. Gunakan format {DATE_HINT}"
DEADLINE_ERROR = "Deadline publish tidak boleh lebih awal daripada tanggal liputan"
MISSING_CREW_ERROR = (
    "Reporter atau redaktur belum terdaftar. Tambahkan kru dengan add-crew"
)


def _to_title(text):
    if not text:
        raise ValueError("Judul tidak boleh kosong")
    return text


def _to_date(text):
    story_date = parse_date(text)
    if story_date is None:
        raise ValueError(INVALID_DATE_ERROR)
    return story_date


def _to_deadline(story_date, text):
    deadline = _to_date(text)
    if deadline < story_date:
        raise ValueError(DEADLINE_ERROR)
    return deadline


def _to_crew_code(store, role, text):
    """Kode harus milik kru dengan role yang diminta. Pesan: 'Reporter tidak valid'."""
    code = normalize_code(text)
    if find_crew(store, code, role) is None:
        raise ValueError(f"{role.capitalize()} tidak valid")
    return code


def _has_reporter_and_editor(store):
    roles = {crew["role"] for crew in store["kru"]}
    return ROLE_REPORTER in roles and ROLE_EDITOR in roles


def _ask_story(store):
    """Menanyakan isian liputan satu per satu. Status awal selalu Assigned."""
    title = ask("Judul: ", _to_title)
    story_date = ask(f"Tanggal liputan ({DATE_HINT}): ", _to_date)
    deadline = ask(
        f"Deadline publish ({DATE_HINT}): ", partial(_to_deadline, story_date)
    )
    reporter = ask("Kode reporter: ", partial(_to_crew_code, store, ROLE_REPORTER))
    editor = ask("Kode redaktur: ", partial(_to_crew_code, store, ROLE_EDITOR))
    return {
        "judul": title,
        "reporter": reporter,
        "redaktur": editor,
        "tanggal_liputan": story_date.isoformat(),
        "deadline_publish": deadline.isoformat(),
        "status": STATUS_ASSIGNED,
    }


def add_story(store):
    """UC07: menambah liputan beserta reporter dan redakturnya (R5)."""
    if not _has_reporter_and_editor(store):
        print(MISSING_CREW_ERROR)
        return
    number = store["next_nomor_liputan"]
    story = {"nomor": number, **_ask_story(store)}
    store["liputan"].append(story)
    store["next_nomor_liputan"] = number + 1
    if not save_data(store):
        store["liputan"].pop()
        store["next_nomor_liputan"] = number
        return
    print(f"Liputan {number} ditambahkan: {story['judul']} ({STATUS_ASSIGNED})")


def visible_stories(store, user):
    """Koordinator melihat semua liputan, reporter dan redaktur hanya miliknya (R6)."""
    if user["role"] == ROLE_COORDINATOR:
        return list(store["liputan"])
    # Nama role sama dengan nama field liputan: "reporter" dan "redaktur".
    return [story for story in store["liputan"] if story[user["role"]] == user["kode"]]


def _crew_label(store, code):
    crew = find_crew(store, code)
    return f"{crew['nama']} ({code})" if crew else code


def _story_row(store, story):
    return (
        story["nomor"],
        story["judul"],
        story["tanggal_liputan"],
        story["deadline_publish"],
        _crew_label(store, story["reporter"]),
        _crew_label(store, story["redaktur"]),
        story["status"],
    )


def list_stories(store, user):
    """UC02: menampilkan liputan yang boleh dilihat beserta nomornya (R6)."""
    stories = visible_stories(store, user)
    if not stories:
        print("Belum ada liputan")
        return
    headers = ("No", "Judul", "Tanggal", "Deadline", "Reporter", "Redaktur", "Status")
    print_table(headers, [_story_row(store, story) for story in stories])
