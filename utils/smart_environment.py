import json
import os
import platform
from pathlib import Path

class SmartEnvironment:
    def __init__(self):
        self.dna_path = self._find_dna()
        self.dna = self._load_dna()
        self.ambiente_atual = self._detectar_ambiente()
        self.config = self.dna.get('ambientes', {}).get(self.ambiente_atual, {})
    
    def _find_dna(self):
        """Encontra o DNA em qualquer ambiente."""
        possiveis = [
            Path('SOUSA_MEMORIA_DNA.json'),
            Path.home() / 'SOUSA_2.0_PRODUCAO' / 'SOUSA_MEMORIA_DNA.json',
            Path.home() / 'SOUSA_ITINGA_V2' / 'SOUSA_MEMORIA_DNA.json',
            Path.home() / 'sousa20' / 'SOUSA_MEMORIA_DNA.json',
            Path('/data/data/com.termux/files/home/sousa20/SOUSA_MEMORIA_DNA.json')
        ]
        
        for p in possiveis:
            if p.exists():
                return p
        
        # Se não encontrar, cria no diretório atual
        return Path('SOUSA_MEMORIA_DNA.json')
    
    def _load_dna(self):
        """Carrega o DNA."""
        try:
            with open(self.dna_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    
    def _detectar_ambiente(self):
        """Detecta automaticamente o ambiente atual."""
        # Termux/Android
        if os.path.exists('/data/data/com.termux'):
            return 'termux'
        
        # Nuvem (GCP)
        if platform.system() == 'Linux' and os.path.exists('/home/sousa'):
            return 'nuvem'
        
        # Desktop (Windows)
        if platform.system() == 'Windows':
            return 'desktop'
        
        # Fallback
        return 'desktop'
    
    def get_pasta_nome(self):
        """Retorna o nome da pasta do ambiente atual."""
        return self.config.get('nome_pasta', 'SOUSA_2.0_PRODUCAO')
    
    def get_caminho_base(self):
        """Retorna o caminho base do ambiente atual."""
        return self.config.get('caminho_base', str(Path.cwd()))
    
    def get_python(self):
        """Retorna o comando Python correto para o ambiente."""
        return self.config.get('python', 'python')
    
    def get_info(self):
        """Retorna informações completas do ambiente."""
        return {
            'ambiente': self.ambiente_atual,
            'pasta': self.get_pasta_nome(),
            'caminho': self.get_caminho_base(),
            'python': self.get_python(),
            'sistema': self.config.get('sistema', platform.system())
        }

# Instância global
SMART_ENV = SmartEnvironment()
