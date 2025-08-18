installer pyenv
  https://github.com/pyenv/pyenv-installer
lister les versions de python
  pyenv install --list
installer la version adequate, dans ce poc on a choisit 3.13.3
  pyenv install 3.13.3
installer poetry pour gerer les dépendance
  curl -sSL https://install.python-poetry.org | python3 -
créer le projet avec poetry
  poetry new pdf_vec_llm
installer le LLM OLLAMA sur la machine
  curl -fsSL https://ollama.com/install.sh | sh
puller le model à utiliser, le premier est pour chat et le 2eme est pour embedding de la data
    ollama pull llama3.2
    ollama pull mxbai-embed-large
installer les dépendances suivantes pour doter le projet par le volet LLM/RAG
    poetry add langchain langchain-ollama langchain-chroma
ajouter les dépendances fastapi motor et pydantic pour le fonctionnement normal de notre application restful 
