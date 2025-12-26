

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0841167df02b4fe5a6f841ea86443a46-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3NDU4NjQsInAiOnsicm9hIjp7Im5zIjpbImIyODdiZDRjLTdkNTAtNDk4NC1hNTdkLTUwMWFhMTI1ZjY2OSJdfSwicnciOnsibnMiOlsiYjI4N2JkNGMtN2Q1MC00OTg0LWE1N2QtNTAxYWExMjVmNjY5Il19fSwicmlkIjoiOTliYjY3MDAtYzc1ZC00OGYxLThhNjAtYmMyOTI1MDZkMWM3In0.P-gw_FeH3b__y9yz-4bsQ5HM5aBsvYicixhIW2Knasxva34pF_9MxBVr3vZDMSJWPvJzpMdgXCscaYNbEPDIBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

