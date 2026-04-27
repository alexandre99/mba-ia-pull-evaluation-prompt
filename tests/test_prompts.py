"""
Testes automatizados para validação de prompts.
"""
import pytest
import yaml
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from utils import validate_prompt_structure

def load_prompts(file_path: str):
    """Carrega prompts do arquivo YAML."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

class TestPrompts:
    # Carregando o prompt otimizado para validação
    PROMPT_FILE = "prompts/bug_to_user_story_v2.yml"
    DATA = load_prompts(PROMPT_FILE)
    PROMPT_CONFIG = DATA.get("bug_to_user_story_v2", {})

    def test_prompt_has_system_prompt(self):
        """Verifica se o campo 'system_prompt' existe e não está vazio."""
        assert "system_prompt" in self.PROMPT_CONFIG
        assert len(self.PROMPT_CONFIG["system_prompt"].strip()) > 0

    def test_prompt_has_role_definition(self):
        """Verifica se o prompt define uma persona (ex: "Você é um Product Manager")."""
        system_prompt = self.PROMPT_CONFIG.get("system_prompt", "").lower()
        role_keywords = ["você é", "you are", "product owner", "product manager", "especialista"]
        assert any(keyword in system_prompt for keyword in role_keywords)

    def test_prompt_mentions_format(self):
        """Verifica se o prompt exige formato Markdown ou User Story padrão."""
        system_prompt = self.PROMPT_CONFIG.get("system_prompt", "").lower()
        format_requirements = ["como", "eu quero", "para que", "user story", "markdown"]
        assert any(req in system_prompt for req in format_requirements)

    def test_prompt_has_few_shot_examples(self):
        """Verifica se o prompt contém exemplos de entrada/saída (técnica Few-shot)."""
        system_prompt = self.PROMPT_CONFIG.get("system_prompt", "").lower()
        example_markers = ["exemplo", "entrada:", "saída:", "few-shot"]
        assert any(marker in system_prompt for marker in example_markers)

    def test_prompt_no_todos(self):
        """Garante que você não esqueceu nenhum `[TODO]` no texto."""
        full_text = str(self.PROMPT_CONFIG).upper()
        assert "[TODO]" not in full_text
        assert "TODO" not in full_text

    def test_minimum_techniques(self):
        """Verifica (através dos metadados do yaml) se pelo menos 2 técnicas foram listadas."""
        techniques = self.PROMPT_CONFIG.get("techniques_used", [])
        assert isinstance(techniques, list)
        assert len(techniques) >= 2

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])