"""Liputan PlotION: kelola liputan dan pantau deadline (R5 sampai R12)."""

from datetime import date
from functools import partial

from crew import ask, find_crew, normalize_code, print_table
from storage import (
    DATE_HINT,
    ROLE_COORDINATOR,
    ROLE_EDITOR,
    ROLE_REPORTER,
    STATUS_ASSIGNED,
    STATUSES,
    parse_date,
    save_data,
)

INVALID_DATE_ERROR = f"Tanggal tidak valid. Gunakan format {DATE_HINT}"
DEADLINE_ERROR = "Deadline publish tidak boleh lebih awal daripada tanggal liputan"
MISSING_CREW_ERROR = (
    "Reporter atau redaktur belum terdaftar. Tambahkan kru dengan add-crew"
)
STORY_NOT_FOUND_ERROR = "Liputan tidak ditemukan"
EMPTY_KEYWORD_ERROR = "Kata kunci tidak boleh kosong"
SEARCH_PROMPT = "Cari judul (Enter untuk lewati): "
NUMBER_ERROR = "Nomor harus berupa angka"

ACCESS_DENIED_ERROR = "Akses ditolak"
UNKNOWN_STATUS_ERROR = "Status tidak dikenal"
TRANSITION_ERROR = "Perpindahan status tidak diizinkan"
NOT_SUBMITTED_ERROR = "Tulisan belum diserahkan reporter"
ALREADY_PUBLISHED_ERROR = "Liputan sudah diterbitkan"

# Urutan STATUSES: Assigned, Writing, Editing, Published.
STATUS_WRITING, STATUS_EDITING, STATUS_PUBLISHED = STATUSES[1:]
REPORTER_TRANSITIONS = {
    STATUS_ASSIGNED: STATUS_WRITING,
    STATUS_WRITING: STATUS_EDITING,
}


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


def search_stories(store, user, keyword):
    """UC02.01: liputan yang judulnya memuat kata kunci, dari yang terlihat (R10)."""
    needle = keyword.lower()
    return [
        story
        for story in visible_stories(store, user)
        if needle in story["judul"].lower()
    ]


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


def _ask_keyword():
    """Mengembalikan kata kunci, atau None jika kru menekan Enter untuk melewati."""
    while True:
        text = input(SEARCH_PROMPT)
        if not text:
            return None
        if text.strip():
            return text.strip()
        print(EMPTY_KEYWORD_ERROR)


def _print_stories(store, stories):
    headers = ("No", "Judul", "Tanggal", "Deadline", "Reporter", "Redaktur", "Status")
    print_table(headers, [_story_row(store, story) for story in stories])


def _show_search_result(store, user, keyword):
    found = search_stories(store, user, keyword)
    if found:
        _print_stories(store, found)
    else:
        print(STORY_NOT_FOUND_ERROR)


def list_stories(store, user):
    """UC02: daftar liputan sesuai role (R6), lalu pencarian opsional (R10)."""
    stories = visible_stories(store, user)
    if not stories:
        print("Belum ada liputan")
        return
    _print_stories(store, stories)
    keyword = _ask_keyword()
    if keyword is not None:
        _show_search_result(store, user, keyword)


def _find_story(store, number_text):
    """Mencari liputan dari nomor yang diketik. Melempar ValueError jika tidak valid."""
    if not (number_text.isascii() and number_text.isdigit()):
        raise ValueError(NUMBER_ERROR)
    number = int(number_text)
    for story in store["liputan"]:
        if story["nomor"] == number:
            return story
    raise ValueError(STORY_NOT_FOUND_ERROR)


def _confirm(prompt):
    return input(prompt).strip().lower() == "y"


def delete_story(store, number_text):
    """UC08: menghapus liputan setelah konfirmasi (R9). Nomor tidak dipakai ulang."""
    try:
        story = _find_story(store, number_text)
    except ValueError as error:
        print(error)
        return
    if not _confirm(f"Hapus liputan {story['nomor']} ({story['judul']})? (y/n): "):
        print("Penghapusan dibatalkan")
        return
    position = store["liputan"].index(story)
    del store["liputan"][position]
    if not save_data(store):
        store["liputan"].insert(position, story)
        return
    print(f"Liputan {story['nomor']} dihapus")


def _to_status(text):
    for status in STATUSES:
        if status.lower() == text.lower():
            return status
    raise ValueError(UNKNOWN_STATUS_ERROR)


def _transition_error(allowed_status):
    if allowed_status is None:
        return TRANSITION_ERROR
    return f"{TRANSITION_ERROR}. Status yang boleh: {allowed_status}"


def _find_owned_story(store, user, number_text):
    """Liputan harus ada dan ditugaskan kepada kru ini (reporter atau redaktur)."""
    story = _find_story(store, number_text)
    # Nama role sama dengan nama field liputan: "reporter" dan "redaktur".
    if story[user["role"]] != user["kode"]:
        raise ValueError(ACCESS_DENIED_ERROR)
    return story


def _to_reporter_target(story, status_text):
    target = _to_status(status_text)
    allowed = REPORTER_TRANSITIONS.get(story["status"])
    if target != allowed:
        raise ValueError(_transition_error(allowed))
    return target


def _to_editor_target(story, status_text):
    target = _to_status(status_text)
    if story["status"] in (STATUS_ASSIGNED, STATUS_WRITING):
        raise ValueError(NOT_SUBMITTED_ERROR)
    if story["status"] == STATUS_PUBLISHED:
        raise ValueError(ALREADY_PUBLISHED_ERROR)
    if target != STATUS_PUBLISHED:
        raise ValueError(_transition_error(STATUS_PUBLISHED))
    return target


def _change_status(store, story, target):
    previous = story["status"]
    story["status"] = target
    if not save_data(store):
        story["status"] = previous
        return
    print(f"Status liputan {story['nomor']} menjadi {target}")


def update_writing_status(store, user, number_text, status_text):
    """UC03: reporter memajukan status liputannya sampai Editing (R7)."""
    try:
        story = _find_owned_story(store, user, number_text)
        target = _to_reporter_target(story, status_text)
    except ValueError as error:
        print(error)
        return
    _change_status(store, story, target)


def update_editing_status(store, user, number_text, status_text):
    """UC04: redaktur menerbitkan liputannya yang berstatus Editing (R8)."""
    try:
        story = _find_owned_story(store, user, number_text)
        target = _to_editor_target(story, status_text)
    except ValueError as error:
        print(error)
        return
    _change_status(store, story, target)


def is_late(story, today):
    """Lewat deadline: deadline sebelum tanggal yang diberikan dan belum Published."""
    deadline = date.fromisoformat(story["deadline_publish"])
    return deadline < today and story["status"] != STATUS_PUBLISHED


def _late_stories(store):
    today = date.today()
    return [story for story in store["liputan"] if is_late(story, today)]


def list_late_stories(store):
    """UC09: menampilkan liputan yang lewat deadline (R11)."""
    stories = _late_stories(store)
    if not stories:
        print("Tidak ada liputan yang lewat deadline")
        return
    _print_stories(store, stories)


def _reminder_message(store, story, code):
    crew = find_crew(store, code)
    recipient = f"{crew['nama']} ({crew['telepon']})" if crew else code
    return (
        f'Untuk {recipient}: Liputan "{story["judul"]}" melewati deadline publish '
        f"{story['deadline_publish']}. Status saat ini: {story['status']}."
    )


def show_reminders(store):
    """UC10: pesan pengingat untuk reporter dan redaktur liputan terlambat (R12).

    Pesan hanya ditampilkan, tidak dikirim.
    """
    stories = _late_stories(store)
    if not stories:
        print("Tidak ada pengingat")
        return
    for story in stories:
        # Nama role sama dengan nama field liputan: "reporter" dan "redaktur".
        for role in (ROLE_REPORTER, ROLE_EDITOR):
            print(_reminder_message(store, story, story[role]))
