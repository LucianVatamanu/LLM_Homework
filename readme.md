Smart Book Recommender

Acest proiect ofera recomandari de carti si rezumate folosind un flux RAG (Retrieval-Augmented Generation) cu OpenAI, ChromaDB si Oracle. Include interfata web (Streamlit) si CLI.

## Structura si module principale

- **populate_books.py** – Populeaza tabela `book_summaries` cu 36 de carti clasice (titlu + rezumat scurt).
- **staginguser.sql** – Creeaza tabelele Oracle necesare (`book_summaries`, `user_queries`) si insereaza date de test.
- **vectorize_books.py** – Vectorizeaza rezumatele din Oracle cu OpenAI Embeddings si le stocheaza in ChromaDB (vector store local).
- **app.py** – Aplicatie Streamlit: recomanda carti, afiseaza rezumate, explica alegerea cu GPT si permite ascultarea raspunsului cu gTTS.
- **chat_cli.py** – CLI simplu: recomanda o carte pe baza intrebarii si explica alegerea cu GPT.
- **chat_cli_tool.py** – CLI avansat: recomanda top 3 carti, foloseste tool calling GPT pentru a extrage rezumatul complet din Oracle.
- **testoracle.py** – Verifica rapid daca tabela `book_summaries` contine date.
- **.env** – Configurare chei si conexiuni (vezi mai jos).

## Pregatire si configurare

### 1. Instaleaza dependentele

```bash
pip install openai chromadb oracledb python-dotenv streamlit gtts
```

### 2. Configureaza fisierul `.env`

Exemplu:

```
OPENAI_API_KEY=sk-...
ORACLE_USER=STAGING
ORACLE_PASSWORD=parola_ta
ORACLE_DSN=localhost:1521/ORCLPDB1
```

### 3. Creeaza si populeaza baza de date Oracle

Ruleaza scriptul SQL:

```bash
sqlplus STAGING/parola@localhost:1521/ORCLPDB1 @staginguser.sql
```

Alternativ, poti folosi `populate_books.py` pentru a insera rapid cele 36 de carti (daca ai deja tabelele create):

```bash
python populate_books.py
```

### 4. Testeaza conexiunea la Oracle

```bash
python testoracle.py
```

### 5. Vectorizeaza cartile in ChromaDB

```bash
python vectorize_books.py
```

## Utilizare

### Aplicatie web (Streamlit)

```bash
streamlit run app.py
```
**Functionalitati:**
- Introduci o intrebare (ex: "vreau o carte despre supraveghere si totalitarism")
- Se filtreaza limbajul ofensator (cu GPT)
- Se cauta cele mai relevante 3 carti in ChromaDB
- Se afiseaza titlurile si rezumatul complet al primei recomandari
- GPT explica alegerea
- Poti asculta raspunsul GPT cu gTTS (Text-to-Speech)

### CLI simplu

```bash
python chat_cli.py
```

### CLI cu tool calling (top 3 + rezumat DB)

```bash
python chat_cli_tool.py
```

## Observatii
- Nu exista `requirements.txt` – instaleaza manual pachetele.
- `.env` este necesar pentru rulare.
- ChromaDB salveaza vectorii local in folderul `chromadb_store/`.
- Pentru rulare completa ai nevoie de Oracle local sau remote cu tabelele definite.

---
Proiect realizat ca prototip pentru testare LLM + RAG + vector search.
.

Pregatirea mediului

Instaleaza dependentele:

pip install -r requirements.txt


Configureaza .env pornind de la .env.example:

OPENAI_API_KEY=sk-...
ORACLE_USER=STAGING
ORACLE_PASSWORD=parola_ta
ORACLE_DSN=localhost/xe
CHROMA_DIR=./chromadb_store
EMBEDDING_MODEL=text-embedding-3-small
CHAT_MODEL=gpt-4o-mini


Creeaza si populeaza baza de date:

sqlplus STAGING/parola@localhost/xe @staginguser.sql


Verifica:

python testoracle.py

Vectorizare

Dupa ce cartile sunt in Oracle, vectorizeaza-le in ChromaDB:

python vectorize_books.py

Lansarea aplicatiei cu Streamlit (cel mai important pas)

Acesta este modul principal de folosire a proiectului.

Porneste aplicatia cu:

streamlit run app.py


Ce se intampla:

In browser vei vedea o pagina cu titlul Smart Book Recommender.

Poti introduce o intrebare (ex. "vreau o carte despre supraveghere si totalitarism").

Aplicatia va:

Verifica limbajul (filtru local + GPT).

Crea embedding pentru intrebare.

Cauta cele mai relevante 3 carti in ChromaDB.

Afisa titlurile si rezumatul complet al primei recomandari.

Cere lui GPT sa explice alegerea.

Optional, poti asculta raspunsul GPT in format audio (gTTS).

Alte moduri de testare

CLI simplu:

python chat_cli.py


CLI cu tool calling:

python chat_cli_tool.py