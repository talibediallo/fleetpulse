from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class VehicleBase(SQLModel):
    """Champs communs, partagés par tous les schémas"""

    license_plate: str = Field(unique=True, index=True, max_length=20)
    brand: str = Field(max_length=50)
    model: str = Field(max_length=50)
    year: int = Field(ge=1950, le=2100)


class Vehicle(VehicleBase, table=True):
    """Le modèle de table : la vérité en base"""

    __tablename__ = "vehicle"

    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )


class VehicleCreate(VehicleBase):
    """Ce que le client envoie pour créer : Pas d'id, pas de timestamps"""


class VehiclePublic(VehicleBase):
    """Ce que l'API renvoie : Tout, y compris ce que le serveur a généré"""

    id: int
    created_at: datetime
    updated_at: datetime


class VehicleUpdate(SQLModel):
    """Update partiel : tous les champs optionnels."""

    license_plate: str | None = Field(default=None, max_length=20)
    brand: str | None = Field(default=None, max_length=50)
    model: str | None = Field(default=None, max_length=50)
    year: int | None = Field(default=None, ge=1950, le=2100)