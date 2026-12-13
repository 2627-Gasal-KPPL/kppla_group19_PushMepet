"""PlotION (Plotingan ITS Online): aplikasi CLI untuk penugasan liputan.

Jalankan dari mana saja dengan: python src/plotion.py
"""

from collections import namedtuple

from crew import add_crew, choose_crew_code, list_crew
from storage import ROLE_COORDINATOR, ROLE_EDITOR, ROLE_REPORTER, ROLES, load_data
from stories import (
    ACCESS_DENIED_ERROR,
    add_story,
    delete_story,
    list_late_stories,
    list_stories,
    show_reminders,
    update_editing_status,
    update_writing_status,
)

PROMPT = "plot> "
UNKNOWN_COMMAND_ERROR = "Perintah tidak dikenal. Ketik help"

# arg_names: isian setelah nama perintah, misalnya "status 2 writing".
Command = namedtuple("Command", "description roles arg_names", defaults=((),))

# Urutan di sini adalah urutan tampil pada help.
COMMANDS = {
    "list": Command("Menampilkan daftar liputan", ROLES),
    "status": Command(
        "Mengubah status liputan miliknya",
        (ROLE_REPORTER, ROLE_EDITOR),
        ("nomor", "status"),
    ),
    "crew": Command("Menampilkan daftar kru", (ROLE_COORDINATOR,)),
    "add-crew": Command("Menambah kru baru", (ROLE_COORDINATOR,)),
    "add-story": Command(
        "Menambah liputan beserta reporter dan redakturnya", (ROLE_COORDINATOR,)
    ),
    "delete": Command(
        "Menghapus liputan setelah konfirmasi", (ROLE_COORDINATOR,), ("nomor",)
    ),
    "late": Command("Menampilkan liputan yang lewat deadline", (ROLE_COORDINATOR,)),
    "remind": Command(
        "Menampilkan pesan pengingat untuk liputan yang lewat deadline",
        (ROLE_COORDINATOR,),
    ),
    "help": Command("Menampilkan perintah yang boleh dipakai", ROLES),
    "exit": Command("Menutup aplikasi", ROLES),
}


def is_allowed(role, command):
    """R2: apakah role boleh memakai perintah."""
    return role in COMMANDS[command].roles


def _usage(name):
    arguments = "".join(f" <{argument}>" for argument in COMMANDS[name].arg_names)
    return name + arguments


def show_help(role):
    usages = {
        _usage(name): command.description
        for name, command in COMMANDS.items()
        if role in command.roles
    }
    width = max(len(usage) for usage in usages)
    print("Perintah yang dapat dipakai:")
    for usage, description in usages.items():
        print(f"  {usage:<{width}}  {description}")


def _update_status(store, user, number_text, status_text):
    if user["role"] == ROLE_REPORTER:
        update_writing_status(store, user, number_text, status_text)
    else:
        update_editing_status(store, user, number_text, status_text)


def _execute(command, store, user, args):
    actions = {
        "list": lambda: list_stories(store, user),
        "status": lambda: _update_status(store, user, *args),
        "crew": lambda: list_crew(store),
        "add-crew": lambda: add_crew(store),
        "add-story": lambda: add_story(store),
        "delete": lambda: delete_story(store, *args),
        "late": lambda: list_late_stories(store),
        "remind": lambda: show_reminders(store),
        "help": lambda: show_help(user["role"]),
    }
    actions[command]()


def run_command(store, user, line):
    """Menjalankan satu perintah. Mengembalikan False jika aplikasi harus ditutup."""
    words = line.split()
    if not words:
        return True
    name, args = words[0].lower(), words[1:]
    if name not in COMMANDS:
        print(UNKNOWN_COMMAND_ERROR)
    elif not is_allowed(user["role"], name):
        print(ACCESS_DENIED_ERROR)
    elif name == "exit":
        return False
    elif len(args) < len(COMMANDS[name].arg_names):
        print(f"Format: {_usage(name)}")
    else:
        _execute(name, store, user, args[: len(COMMANDS[name].arg_names)])
    return True


def main():
    store = load_data()
    try:
        user = choose_crew_code(store)
        print(f"Masuk sebagai {user['nama']} ({user['role']})")
        show_help(user["role"])
        running = True
        while running:
            running = run_command(store, user, input(PROMPT))
    except (EOFError, KeyboardInterrupt):
        print()
    print("Sampai jumpa")


if __name__ == "__main__":
    main()
