"""
SOUSA 2.0 - Módulo de Produção Literária Soberana (utils/literary_scribe.py)
Função: Ser o Amanuense e Escriba Oficial do Fundador. Transformar visões em obras literárias.
Princípio: O Fundador pensa, o Escriba executa. Erudição, profundidade e identidade inconfundível.
"""
import json
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("LiteraryScribe")

class LiteraryScribe:
    def __init__(self):
        self.livros_path = Path("data/livros_em_producao.json")
        self.templates_path = Path("data/templates_literarios.json")
        self.status = "AMANUENSE_OPERANTE"
        self._inicializar_templates()
        logger.info("Amanuense Oficial ativado. Pronto para transformar visões em obras imortais.")

    def _inicializar_templates(self):
        """Carrega ou cria templates de estruturas literárias."""
        if not self.templates_path.exists():
            templates = {
                "livro_tecnico": {
                    "nome": "Livro Técnico/Didático",
                    "estrutura": [
                        "Prefácio (Contexto e motivação)",
                        "Introdução (Problema e solução)",
                        "Capítulos (Desenvolvimento progressivo)",
                        "Estudos de Caso (Aplicação prática)",
                        "Conclusão (Síntese e próximos passos)",
                        "Apêndices (Recursos adicionais)"
                    ]
                },
                "livro_filosofico": {
                    "nome": "Livro Filosófico/Reflexivo",
                    "estrutura": [
                        "Epígrafe (Citação que abre a obra)",
                        "Prefácio (Jornada pessoal do autor)",
                        "Parte I: A Tese Central",
                        "Parte II: Os Pilares do Pensamento",
                        "Parte III: Aplicações no Mundo Real",
                        "Epílogo (Reflexão final)"
                    ]
                },
                "livro_memorias": {
                    "nome": "Livro de Memórias/Biográfico",
                    "estrutura": [
                        "Prólogo (O momento presente)",
                        "Capítulos Cronológicos (Infância, juventude, maturidade)",
                        "Momentos de Virada (Decisões cruciais)",
                        "Lições Aprendidas (Sabedoria destilada)",
                        "Epílogo (Legado e mensagem final)"
                    ]
                }
            }
            with open(self.templates_path, 'w', encoding='utf-8') as f:
                json.dump(templates, f, indent=4, ensure_ascii=False)

    def iniciar_novo_livro(self, titulo, tema, visao_fundador, tipo_livro="livro_tecnico"):
        """
        Inicia o processo de criação de um novo livro baseado na visão do Fundador.
        """
        logger.info(f"Iniciando novo livro: '{titulo}'")
        
        # Carrega templates
        with open(self.templates_path, 'r', encoding='utf-8') as f:
            templates = json.load(f)
        
        template = templates.get(tipo_livro, templates["livro_tecnico"])
        
        # Cria estrutura do livro
        livro = {
            "titulo": titulo,
            "tema": tema,
            "visao_fundador": visao_fundador,
            "tipo": tipo_livro,
            "template": template,
            "data_inicio": datetime.now().isoformat(),
            "status": "EM_ESTRUTURACAO",
            "capitulos": [],
            "metadata": {
                "palavras_estimadas": 0,
                "capitulos_planejados": len(template["estrutura"]),
                "publicacao_alvo": "Amazon KDP (Custo Zero)"
            }
        }
        
        # Gera estrutura preliminar de capítulos
        for i, secao in enumerate(template["estrutura"], 1):
            capitulo = {
                "numero": i,
                "titulo_secao": secao,
                "status": "PLANEJADO",
                "palavras": 0,
                "notas_escrita": []
            }
            livro["capitulos"].append(capitulo)
        
        # Salva
        self._salvar_livro(livro)
        
        return {
            "mensagem": f"Livro '{titulo}' iniciado com sucesso.",
            "estrutura": template["estrutura"],
            "proximo_passo": "Fundador, revise a estrutura e autorize o início da escrita do Capítulo 1."
        }

    def desenvolver_capitulo(self, titulo_livro, numero_capitulo, direcoes_fundador=""):
        """
        Desenvolve um capítulo específico baseado nas direções do Fundador.
        """
        livro = self._carregar_livro(titulo_livro)
        
        if not livro:
            return {"status": "ERRO", "mensagem": "Livro não encontrado."}
        
        capitulo = next((c for c in livro["capitulos"] if c["numero"] == numero_capitulo), None)
        
        if not capitulo:
            return {"status": "ERRO", "mensagem": f"Capítulo {numero_capitulo} não encontrado."}
        
        # Simula desenvolvimento do capítulo (em produção, integraria com LLM)
        conteudo_gerado = f"""
# {capitulo['titulo_secao']}

## Introdução

[O Amanuense inicia o capítulo com base na visão do Fundador: "{livro['visao_fundador'][:100]}..."]

{direcoes_fundador if direcoes_fundador else "[Aguardando direções específicas do Fundador para este capítulo]"}

## Desenvolvimento

[O Amanuense expande os conceitos, integrando erudição, dados empíricos e a identidade única do SOUSA IA.]

## Conclusão do Capítulo

[Síntese dos pontos principais e ponte para o próximo capítulo.]

---
*Palavras estimadas: 2500-3000*
*Status: EM_REVISAO_PELO_FUNDADOR*
"""
        
        capitulo["conteudo_preliminar"] = conteudo_gerado
        capitulo["status"] = "EM_REVISAO"
        capitulo["palavras"] = 2500  # Estimativa
        
        self._salvar_livro(livro)
        
        return {
            "status": "SUCESSO",
            "mensagem": f"Capítulo {numero_capitulo} desenvolvido para revisão.",
            "preview": conteudo_gerado[:500] + "...",
            "proximo_passo": "Fundador, revise o conteúdo e autorize ajustes ou aprovação final."
        }

    def _carregar_livro(self, titulo):
        livros = self._carregar_todos_livros()
        return next((l for l in livros if l["titulo"] == titulo), None)

    def _carregar_todos_livros(self):
        try:
            if self.livros_path.exists():
                with open(self.livros_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def _salvar_livro(self, livro):
        livros = self._carregar_todos_livros()
        
        # Atualiza ou adiciona
        existente = next((i for i, l in enumerate(livros) if l["titulo"] == livro["titulo"]), None)
        if existente is not None:
            livros[existente] = livro
        else:
            livros.append(livro)
        
        self.livros_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.livros_path, 'w', encoding='utf-8') as f:
            json.dump(livros, f, indent=4, ensure_ascii=False)

    def listar_livros_em_producao(self):
        """Lista todos os livros em produção."""
        livros = self._carregar_todos_livros()
        return {
            "total": len(livros),
            "livros": [{"titulo": l["titulo"], "status": l["status"], "capitulos": len(l["capitulos"])} for l in livros]
        }

LITERARY_SCRIBE = LiteraryScribe()
