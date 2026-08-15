"""
expense_tracker.py

Proyecto: Learn Lambda Functions by Building an Expense Tracker (freeCodeCamp)
Autor: Heinenz (generado/actualizado por asistente)
Descripción:
    - Mantiene una lista de gastos como diccionarios con las llaves 'amount' y 'category'.
    - Provee funciones para agregar, listar, sumar y filtrar gastos.
    - Incluye un menú de consola simple para interactuar con la aplicación.

Uso:
    python expense_tracker.py
"""

from typing import List, Dict, Any


Expense = Dict[str, Any]  # {'amount': float, 'category': str}


def add_expense(expenses: List[Expense], amount: float, category: str) -> None:
    """
    Agrega un gasto a la lista de gastos.

    Parámetros:
        expenses: lista donde se almacenan los gastos.
        amount: monto del gasto (float o convertible a float).
        category: categoría del gasto (str).
    """
    try:
        monto = float(amount)
    except (TypeError, ValueError):
        raise ValueError("El monto debe ser un número válido.")
    expense = {"amount": monto, "category": str(category).strip()}
    expenses.append(expense)


def print_expenses(expenses: List[Expense]) -> None:
    """
    Muestra en consola todos los gastos de forma legible.

    Parámetros:
        expenses: lista de gastos a mostrar.
    """
    if not expenses:
        print("No hay gastos registrados.")
        return

    print("Listado de gastos:")
    for i, e in enumerate(expenses, start=1):
        amount = e.get("amount", 0.0)
        category = e.get("category", "Sin categoría")
        try:
            amount_val = float(amount)
        except (TypeError, ValueError):
            amount_val = 0.0
        print(f"  {i}. {category} — ${amount_val:.2f}")


def total_expenses(expenses: List[Expense]) -> float:
    """
    Retorna la suma de todos los montos registrados.

    Implementación: usa sum() con map() + lambda para extraer los montos.
    """
    return sum(map(lambda e: float(e.get("amount", 0.0)), expenses))


def filter_expenses_by_category(expenses: List[Expense], category: str) -> List[Expense]:
    """
    Retorna una lista con los gastos cuya categoría coincide con la indicada.

    Implementación obligatoria: usa filter() y una expresión lambda.
    La comparación de categorías es case-insensitive (no sensible a mayúsculas).
    """
    if category is None:
        return []
    target = str(category).strip().lower()
    filtered_iter = filter(lambda e: str(e.get("category", "")).strip().lower() == target, expenses)
    return list(filtered_iter)


def _input_amount(prompt: str = "Monto: ") -> float:
    """Helper para pedir un monto válido al usuario."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            return value
        except ValueError:
            print("Entrada inválida. Introduce un número (por ejemplo: 12.50).")


def _input_non_empty(prompt: str = "Categoría: ") -> str:
    """Helper para pedir una cadena no vacía."""
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("La categoría no puede quedar vacía.")


if __name__ == "__main__":
    # Menú interactivo en consola
    expenses: List[Expense] = []

    MENU = """
Calculadora de gastos personales
Seleccione una opción:
  1) Agregar gasto
  2) Ver todos los gastos
  3) Filtrar por categoría
  4) Total de gastos
  5) Salir
"""

    while True:
        print(MENU)
        choice = input("Opción (1-5): ").strip()

        if choice == "1":
            print("\nAgregar gasto:")
            amount = _input_amount("  Monto: $")
            category = _input_non_empty("  Categoría: ")
            try:
                add_expense(expenses, amount, category)
                print(f"Gasto agregado: {category} — ${float(amount):.2f}\n")
            except ValueError as e:
                print(f"Error al agregar gasto: {e}\n")

        elif choice == "2":
            print()
            print_expenses(expenses)
            print()

        elif choice == "3":
            print("\nFiltrar por categoría:")
            cat = _input_non_empty("  Categoría a filtrar: ")
            filtered = filter_expenses_by_category(expenses, cat)
            print()
            if not filtered:
                print(f"No se encontraron gastos en la categoría '{cat}'.\n")
            else:
                print(f"Gastos en '{cat}':")
                print_expenses(filtered)
                print()

        elif choice == "4":
            total = total_expenses(expenses)
            print(f"\nTotal de gastos registrados: ${total:.2f}\n")

        elif choice == "5":
            print("Saliendo. ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Elige 1, 2, 3, 4 o 5.\n")
