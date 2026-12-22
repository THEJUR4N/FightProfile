"""Demostrador independiente del modelo de asignación de perfiles por casilla.

No conoce los archivos, direcciones de memoria ni recursos de ningún videojuego.
Todos los nombres y datos de ejemplo son sintéticos.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Profile:
    key: str
    name: str
    model: str
    voice: str


@dataclass(frozen=True)
class Seat:
    number: int
    role: str
    profile: str


@dataclass(frozen=True)
class LoadedSeat:
    number: int
    profile: str
    model: str
    voice: str
    instance: str


def validate(seats: list[Seat], profiles: dict[str, Profile]) -> None:
    """Reject ambiguous physical seats, missing profiles and unsupported roles."""
    if not 2 <= len(seats) <= 4:
        raise ValueError("La partida de demostración admite entre dos y cuatro casillas.")
    if sorted(s.number for s in seats) != list(range(1, len(seats) + 1)):
        raise ValueError("Las casillas deben ser únicas y consecutivas.")
    if any(s.role not in ("human", "cpu") for s in seats):
        raise ValueError("Rol desconocido.")
    if not any(s.role == "human" for s in seats):
        raise ValueError("Debe existir al menos una casilla humana.")
    if any(s.profile not in profiles for s in seats):
        raise ValueError("Perfil de luchador no reconocido.")


def plan(seats: list[Seat], profiles: dict[str, Profile]) -> list[LoadedSeat]:
    """Build one instance for each physical seat, not one per profile or role."""
    validate(seats, profiles)
    result = []
    for seat in sorted(seats, key=lambda s: s.number):
        profile = profiles[seat.profile]
        result.append(LoadedSeat(
            seat.number, profile.key, profile.model, profile.voice,
            instance=f"actor-{seat.number}",
        ))
    return result


def audit(expected: list[LoadedSeat], actual: list[LoadedSeat]) -> list[str]:
    """Detect incorrect model/voice assignments and repeated live instances."""
    errors: list[str] = []
    expected_by_seat = {x.number: x for x in expected}
    actual_by_seat = {x.number: x for x in actual}
    if len(actual_by_seat) != len(actual):
        errors.append("Casillas duplicadas en la carga.")
    for number in sorted(expected_by_seat.keys() - actual_by_seat.keys()):
        errors.append(f"P{number}: no fue cargada.")
    for number in sorted(actual_by_seat.keys() - expected_by_seat.keys()):
        errors.append(f"P{number}: casilla inesperada.")
    seen: set[str] = set()
    for item in actual:
        if item.instance in seen:
            errors.append(f"P{item.number}: instancia reutilizada.")
        seen.add(item.instance)
        wanted = expected_by_seat.get(item.number)
        if wanted is None:
            continue
        for field in ("profile", "model", "voice"):
            if getattr(item, field) != getattr(wanted, field):
                errors.append(f"P{item.number}: {field} incorrecto.")
    return errors


def simulate(expected: list[LoadedSeat], *, defect: bool = False) -> list[LoadedSeat]:
    """Synthetic loader: optionally reproduce an alias between two seats."""
    result = list(expected)
    if defect and len(result) >= 3:
        a, b = result[1], result[2]
        result[2] = LoadedSeat(b.number, a.profile, a.model, a.voice, a.instance)
    return result


def sample():
    profiles = {
        "red": Profile("red", "Cobre", "model-copper", "voice-1"),
        "blue": Profile("blue", "Azul", "model-blue", "voice-2"),
        "grey": Profile("grey", "Niebla", "model-grey", "voice-3"),
    }
    seats = [
        Seat(1, "human", "red"), Seat(2, "cpu", "blue"),
        Seat(3, "cpu", "grey"), Seat(4, "cpu", "grey"),
    ]
    return seats, profiles


def gui() -> None:
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("FightProfile | demostrador independiente")
    root.geometry("740x460")
    root.minsize(740, 460)
    outer = ttk.Frame(root, padding=20)
    outer.pack(fill="both", expand=True)
    ttk.Label(outer, text="FightProfile", font=("Segoe UI", 24, "bold")).pack(anchor="w")
    ttk.Label(outer, text="Simulación local de casillas, perfiles, modelos y voces.").pack(anchor="w", pady=(0, 12))
    seats, catalog = sample()
    options = {p.name: p.key for p in catalog.values()}
    selection = []
    fields = ttk.LabelFrame(outer, text="Plan de partida (cuatro casillas)", padding=10)
    fields.pack(fill="x")
    for s in seats:
        ttk.Label(fields, text=f"P{s.number} · {s.role.upper()}").grid(row=0, column=s.number-1, padx=8)
        var = tk.StringVar(value=catalog[s.profile].name)
        ttk.Combobox(fields, textvariable=var, values=list(options), state="readonly", width=14).grid(row=1, column=s.number-1, padx=8)
        selection.append(var)

    defect = tk.BooleanVar()
    ttk.Checkbutton(outer, text="Simular error de recurso compartido entre dos casillas", variable=defect).pack(anchor="w", pady=10)
    table = ttk.Treeview(outer, columns=("seat", "name", "model", "voice", "actor"), show="headings", height=4)
    for column, title, width in (("seat", "Casilla", 60), ("name", "Perfil", 100),
                                  ("model", "Modelo", 140), ("voice", "Voz", 120),
                                  ("actor", "Instancia", 120)):
        table.heading(column, text=title)
        table.column(column, width=width, anchor="center")
    table.pack(fill="x")
    status = tk.StringVar()
    ttk.Label(outer, textvariable=status, wraplength=675).pack(anchor="w", pady=12)
    def run():
        wanted = plan([Seat(s.number, s.role, options[v.get()]) for s,v in zip(seats,selection)], catalog)
        loaded = simulate(wanted, defect=defect.get())
        for row in table.get_children():
            table.delete(row)
        for x in loaded:
            table.insert("", "end", values=(f"P{x.number}", catalog[x.profile].name, x.model, x.voice, x.instance))
        errors = audit(wanted, loaded)
        status.set("Correcto: una instancia por casilla y voz/modelo según perfil." if not errors else "Error detectado: " + " ".join(errors))
    ttk.Button(outer, text="Simular y validar carga", command=run).pack(anchor="e")
    run()
    root.mainloop()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gui", action="store_true", help="Abrir la interfaz de demostración")
    parser.add_argument("--defect", action="store_true", help="Simular una carga defectuosa")
    args = parser.parse_args()
    if args.gui:
        gui()
        return
    seats, profiles = sample()
    expected = plan(seats, profiles)
    loaded = simulate(expected, defect=args.defect)
    errors = audit(expected, loaded)
    print(json.dumps({"expected": [asdict(p) for p in expected],
                      "loaded": [asdict(p) for p in loaded], "errors": errors},
                     ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
