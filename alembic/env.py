
import os
from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine, pool, text

from backend.app.database.base import Base
from backend.app.database.connection import engine

import backend.app.models


config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

migration_database = os.getenv("ALEMBIC_DATABASE")

migration_url = engine.url

if migration_database:
    migration_url = engine.url.set(
        database=migration_database
    )


def run_migrations_offline():
    context.configure(
        url=migration_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    migration_engine = create_engine(
        migration_url,
        poolclass=pool.NullPool
    )

    try:
        with migration_engine.connect() as connection:

            database_name = connection.execute(
                text("SELECT current_database()")
            ).scalar_one()

            print(f"Migration database: {database_name}")

            if database_name != migration_url.database:
                raise RuntimeError("Unexpected database target")

            connection.rollback()

            context.configure(
                connection=connection,
                target_metadata=target_metadata,
                compare_type=True
            )

            with context.begin_transaction():
                context.run_migrations()

    finally:
        migration_engine.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
