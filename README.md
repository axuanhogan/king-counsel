## Requirements
- python 3.12
- pip
- ollama
- Clash Royale API Token

## Quick Start
Install requirements
```shell
pip install -r requirements.txt
```

Pull Ollama models
```shell
ollama pull gemma4:e2b
ollama pull nomic-embed-text
```

Configure ```CR_API_TOKEN``` in .env
```text
CR_API_TOKEN=<your token>
```