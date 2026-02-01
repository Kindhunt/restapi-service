from sqlalchemy import create_engine, URL
from denv.denv import db_user, db_pass, db_port, db_host, db_name

url_object = URL.create(
    "postgresql",
    username=db_user,
    password=db_pass,
    port=db_port,
    host=db_host,
    database=db_name,
)

engine = create_engine(url_object)

