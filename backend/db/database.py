from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base

# This creates a local sqlite file names nettrac.db in the backend folder
SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./nettrac.db"

# Create the async engine
engine = create_async_engine(
	SQLALCHEMY_DATABASE_URL, 
	echo=False, # Set to True if you want to see raw sql queries print in the terminal
	connect_args={"check_same_thread": False}
)

# Async session factory
AsyncSessionLocal = async_sessionmaker(
	bind=engine,
	class_=AsyncSession,
	expire_on_commit=False
)

# Base class for our ORM models
Base = declarative_base()

# Dependency to get a DB session in our fastAPI routes
async def get_db():
	async with AsyncSessionLocal() as session:
		yield session