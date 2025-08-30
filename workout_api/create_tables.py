# create_tables.py
import asyncio
from workout_api.atleta.models import AtletaModel
from workout_api.categorias.models import CategoriaModel
from workout_api.centro_treinamento.models import CentroTreinamentoModel
from workout_api.contrib.db import engine

async def create_all_tables():
    async with engine.begin() as conn:
        await conn.run_sync(CategoriaModel.metadata.create_all)
        await conn.run_sync(CentroTreinamentoModel.metadata.create_all)
        await conn.run_sync(AtletaModel.metadata.create_all)

if __name__ == "__main__":
    asyncio.run(create_all_tables())
    print("✅ Todas as tabelas foram criadas com sucesso no banco de dados.")
