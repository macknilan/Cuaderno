"""Demuestra cómo distinguir un argumento omitido de None."""

import pickle

MISSING = sentinel("MISSING")


def display_name(name: str | None | MISSING = MISSING) -> str:
    if name is MISSING:
        return "No se proporcionó ningún nombre."
    if name is None:
        return "Se proporcionó None explícitamente."
    return f"Nombre: {name}"


def main() -> None:
    print(f"Argumento omitido: {display_name()}")
    print(f"None explícito: {display_name(None)}")
    print(f"Nombre recibido: {display_name('Ada')}")
    print(f"Representación legible: {MISSING!r}")
    preserves_identity = pickle.loads(pickle.dumps(MISSING)) is MISSING
    print(f"¿pickle conserva la identidad?: {preserves_identity}")


if __name__ == "__main__":
    main()
