from sqlalchemy.ext.asyncio import( 
    create_async_engine,
    async_sessionmaker,
)

from app.config import DATABASE_URL

# Create the async engine and sessionmaker
engine = create_async_engine(DATABASE_URL,
                              echo=True)

session_factory = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)
