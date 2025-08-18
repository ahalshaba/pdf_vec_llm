installer pyenv  
&nbsp;&nbsp;&nbsp;https://github.com/pyenv/pyenv-installer  
lister les versions de python  
&nbsp;&nbsp;&nbsp;pyenv install --list  
installer la version adequate, dans ce poc on a choisit 3.13.3  
&nbsp;&nbsp;&nbsp;pyenv install 3.13.3  
installer poetry pour gerer les dépendance  
&nbsp;&nbsp;&nbsp;curl -sSL https://install.python-poetry.org | python3 -  
créer le projet avec poetry  
&nbsp;&nbsp;&nbsp;poetry new pdf_vec_llm  
installer le LLM OLLAMA sur la machine  
&nbsp;&nbsp;&nbsp;curl -fsSL https://ollama.com/install.sh | sh  
puller le model à utiliser, le premier est pour chat et le 2eme est pour embedding de la data  
&nbsp;&nbsp;&nbsp;ollama pull llama3.2  
&nbsp;&nbsp;&nbsp;ollama pull mxbai-embed-large  
installer les dépendances suivantes pour doter le projet par le volet LLM/RAG  
&nbsp;&nbsp;&nbsp;poetry add langchain langchain-ollama langchain-chroma  
ajouter les dépendances fastapi motor et pydantic pour le fonctionnement normal de notre application restful
&nbsp;&nbsp;&nbsp;poetry add fastapi motor pydantic[dotenv] uvicorn
lancer l'application
&nbsp;&nbsp;&nbsp;poetry run uvicorn app.main:app --reload --env-file .env



