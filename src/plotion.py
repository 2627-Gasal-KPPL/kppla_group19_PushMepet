"""PlotION (Plotingan ITS Online): aplikasi CLI untuk penugasan liputan.

Jalankan dari mana saja dengan: python src/plotion.py
"""

from collections import namedtuple

from crew import add_crew, choose_crew_code, list_crew
from storage import ROLE_COORDINATOR, ROLES, load_data
from stories import add_story, list_stories

PROMPT = "plot> "
UNKNOWN_COMMAND_ERROR = "Perintah tidak dikenal. Ketik help"
ACCESS_DENIED_ERROR = "Akses ditolak"

Command = namedtuple("Command", "description roles")

# Urutan di sini adalah urutan tampil pada help.
COMMANDS = {
    "list": Command("Menampilkan daftar liputan", ROLES),
    "crew": Command("Menampilkan daftar kru", (ROLE_COORDINATOR,)),
    "add-crew": Command("Menambah kru baru", (ROLE_COORDINATOR,)),
    "add-story": Command(
        "Menambah liputan beserta reporter dan redakturnya", (ROLE_COORDINATOR,)
    ),
    "help": Command("Menampilkan perintah yang boleh dipakai", ROLES),
    "exit": Command("Menutup aplikasi", ROLES),
}


def is_allowed(role, command):
    """R2: apakah role boleh memakai perintah."""
    return role in COMMANDS[command].roles


def show_help(role):
    allowed = {
        name: command for name, command in COMMANDS.items() if role in command.roles
    }
    width = max(len(name) for name in allowed)
    print("Perintah yang dapat dipakai:")
    for name, command in allowed.items():
        print(f"  {name:<{width}}  {command.description}")


def _execute(command, store, user):
    if command == "list":
        list_stories(store, user)
    elif command == "crew":
        list_crew(store)
    elif command == "add-crew":
        add_crew(store)
    elif command == "add-story":
        add_story(store)
    elif command == "help":
        show_help(user["role"])


def run_command(store, user, line):
    """Menjalankan satu perintah. Mengembalikan False jika aplikasi harus ditutup."""
    words = line.split()
    if not words:
        return True
    command = words[0].lower()
    if command not in COMMANDS:
        print(UNKNOWN_COMMAND_ERROR)
    elif not is_allowed(user["role"], command):
        print(ACCESS_DENIED_ERROR)
    elif command == "exit":
        return False
    else:
        _execute(command, store, user)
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
