from beanie import init_beanie, Document
from app.db.models import DOCUMENT_MODELS
from motor.motor_asyncio import AsyncIOMotorClient
from app.core import LOGGER, SETTINGS


class MongoDatabase:
    def __init__(self, database_name: str, document_models: list[Document]):
        self.client: AsyncIOMotorClient | None = None
        self.document_models = document_models
        self.database_name = database_name

    async def connect(self):
        self.client = AsyncIOMotorClient(SETTINGS.MONGO_URI)
        await init_beanie(
            database=self.client[self.database_name],
            document_models=self.document_models,
        )
        for model in self.document_models:
            if (
                model.get_settings().name
                not in await self.client[self.database_name].list_collection_names()
            ):
                await self.client[self.database_name].create_collection(
                    model.get_settings().name
                )
        LOGGER.info("MongoDB connection initialized")

    async def disconnect(self):
        if self.client:
            self.client.close()
            LOGGER.info("MongoDB connection closed")


APP_STORE = MongoDatabase(SETTINGS.MONGO_DB, DOCUMENT_MODELS)
