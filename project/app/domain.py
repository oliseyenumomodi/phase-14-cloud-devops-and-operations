from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class DependencyState:
    database: bool
    migrations_current: bool

def readiness(state: DependencyState) -> tuple[bool, tuple[str, ...]]:
    failures: list[str] = []
    if not state.database:
        failures.append("database")
    if not state.migrations_current:
        failures.append("migrations")
    return (not failures, tuple(failures))

def release_is_healthy(
    readiness_ok: bool,
    smoke_ok: bool,
    error_rate: float,
    maximum_error_rate: float = 0.05,
) -> bool:
    if not 0 <= error_rate <= 1:
        raise ValueError("Error rate must be between zero and one.")
    return readiness_ok and smoke_ok and error_rate <= maximum_error_rate

def backup_is_acceptable(
    age_hours: float,
    restore_verified: bool,
    recovery_point_objective_hours: float,
) -> bool:
    if age_hours < 0 or recovery_point_objective_hours <= 0:
        raise ValueError("Backup age and recovery objective are invalid.")
    return age_hours <= recovery_point_objective_hours and restore_verified
