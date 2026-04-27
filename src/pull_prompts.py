"""
Script para fazer pull de prompts do LangSmith Prompt Hub.

Este script:
1. Conecta ao LangSmith usando credenciais do .env
2. Faz pull dos prompts do Hub
3. Salva localmente em prompts/bug_to_user_story_v1.yml

SIMPLIFICADO: Usa serialização nativa do LangChain para extrair prompts.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain import hub
from langsmith import Client
from utils import save_yaml, check_env_vars, print_section_header

load_dotenv()


def pull_prompts_from_langsmith():
    client = Client()
    prompt = client.pull_prompt("leonanluppi/bug_to_user_story_v1")
    
    # Converte o prompt retornado para um dicionário serializável
    return prompt.dict()


def main():
    """Função principal"""
    print_section_header("Iniciando Pull do LangSmith")
    
    # Puxa o prompt
    prompt_data = pull_prompts_from_langsmith()
    
    # Define o caminho e garante que a pasta exista
    output_path = "prompts/raw_prompts.yml"
    os.makedirs("prompts", exist_ok=True)
    
    # Salva o arquivo usando a função do seu utils
    save_yaml(prompt_data, output_path)
    print(f"Pronto! Prompt salvo em: {output_path}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())