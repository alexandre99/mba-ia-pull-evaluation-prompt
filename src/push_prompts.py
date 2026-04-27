"""
Script para fazer push de prompts otimizados ao LangSmith Prompt Hub.
"""

import os
import sys
from dotenv import load_dotenv
from langchain import hub
from langchain_core.prompts import ChatPromptTemplate
from utils import load_yaml, check_env_vars, print_section_header

load_dotenv()

def validate_prompt(prompt_data: dict) -> tuple[bool, list]:
    """
    Valida se o dicionário do prompt contém os campos obrigatórios.
    """
    errors = []
    required_fields = ["system_prompt", "user_prompt", "description"]
    
    for field in required_fields:
        if field not in prompt_data:
            errors.append(f"Campo obrigatório ausente: {field}")
            
    return len(errors) == 0, errors


def push_prompt_to_langsmith(prompt_name: str, prompt_data: dict) -> bool:
    """
    Cria o ChatPromptTemplate e faz o push para o LangSmith Hub.
    """
    try:
        # 1. Preparar o template de chat
        prompt_template = ChatPromptTemplate.from_messages([
            ("system", prompt_data["system_prompt"]),
            ("user", prompt_data["user_prompt"]),
        ])

        # 2. Definir o nome completo (handle/nome)
        # O handle deve ser seu username do LangSmith configurado no env ou direto aqui
        ls_handle = os.getenv("LANGSMITH_USER_HANDLE", "seu_username")
        full_repo_path = f"{ls_handle}/{prompt_name}"

        # 3. Fazer o Push
        hub.push(
            repo_full_name=full_repo_path,
            object=prompt_template,
            new_repo_description=prompt_data["description"],
            new_repo_is_public=True
        )
        
        print(f"Sucesso! Prompt disponível em: https://smith.langchain.com/hub/{full_repo_path}")
        return True

    except Exception as e:
        print(f"Erro ao subir prompt '{prompt_name}': {e}")
        return False


def main():
    print_section_header("Iniciando Push de Prompts para LangSmith")

    # Verifica se as variáveis de ambiente necessárias existem
    if not check_env_vars(["LANGSMITH_API_KEY"]):
        return 1

    file_path = "prompts/bug_to_user_story_v2.yml"
    
    # Carrega o YAML
    data = load_yaml(file_path)
    if not data:
        print(f"Erro: Não foi possível carregar o arquivo {file_path}")
        return 1

    # Itera sobre os prompts no arquivo (no nosso caso, bug_to_user_story_v2)
    success_count = 0
    for p_name, p_content in data.items():
        print(f"\nProcessando prompt: {p_name}...")
        
        # Validação
        is_valid, errors = validate_prompt(p_content)
        if not is_valid:
            print(f"Prompt inválido: {', '.join(errors)}")
            continue

        # Push
        if push_prompt_to_langsmith(p_name, p_content):
            success_count += 1

    print(f"\n--- Finalizado: {success_count} prompt(s) enviados com sucesso. ---")
    return 0 if success_count > 0 else 1


if __name__ == "__main__":
    sys.exit(main())