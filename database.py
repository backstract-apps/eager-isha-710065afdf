

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fa96ba80e2fc449eb2809bbaf026c12f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI2ODk3ODEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNiYzhiLTVkMDEtN2U2Ny05Yjc4LTUyODVmYWY0MjkzZiJdfSwicnciOnsibnMiOlsiMDE5Y2JjOGItNWQwMS03ZTY3LTliNzgtNTI4NWZhZjQyOTNmIl19fSwicmlkIjoiOTQzZGNhZTgtZmE5NS00Nzk3LWE5YjItZGFkM2QzZjhhNWFkIn0.QJOnuJWTJf6wgpwUUEt9oc-YV22Ym8XsJlv6dj5nzgGDFfYDyjlUBhsVPY-i3FquID2CrI5HGpZdiaCAralSDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

