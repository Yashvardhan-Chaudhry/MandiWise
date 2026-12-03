"""Start the hosted application with its database schema up to date."""
import os
from pathlib import Path

import uvicorn
from alembic import command
from alembic.config import Config

if __name__ == "__main__":
    url = os.environ["DATABASE_URL"]
    if url.startswith("postgresql://"):
        os.environ["DATABASE_URL"] = url.replace("postgresql://", "postgresql+psycopg://", 1)
    command.upgrade(Config(str(Path(__file__).with_name("alembic.ini"))), "head")
    uvicorn.run("mandiwise_transport.api:create_app", factory=True, host="0.0.0.0",
                port=int(os.environ.get("PORT", 8000)), proxy_headers=True,
                forwarded_allow_ips=os.environ.get("FORWARDED_ALLOW_IPS", "127.0.0.1"))
