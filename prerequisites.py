#install required packages
#pip install openai chromadb oracledb python-dotenv
#pip install streamlit
import oracledb

USERNAME = "STAGING"
PASSWORD = "qwertyuiop"
DSN = "localhost:1521/ORCLPDB1"  

connection = oracledb.connect(
    user=USERNAME,
    password=PASSWORD,
    dsn=DSN
)