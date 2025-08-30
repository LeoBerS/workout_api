from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from workout_api.contrib.models import BaseModel
from uuid import uuid4

class CategoriaModel(BaseModel):
    __tablename__ = 'categorias'

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    atleta: Mapped['AtletaModel'] = relationship(back_populates="categoria")
