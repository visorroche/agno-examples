#Example Agno Code

Para iniciar rode 
```
pip install uv
```

Para iniciar um projeto uv
```
uv init
uv venv
```

Para instalar as dependencias
```
uv add agno
uv add python-dotenv
uv add ipykernel
uv add groq
uv add openai
uv add ipywidgets
uv add fastapi
uv add uvicorn
```

Para configurar as llms crie um arquivo .env
```
OPENAI_API_KEY=
GROQ_API_KEY=
TAVILY_API_KEY=
```

Para rodar um dos arquivos de exemplo você pode rodar o comando
```
uv run 2_use_custom_tool.py
```

Quando você usa o playground ele vai mostrar o link para o playground

