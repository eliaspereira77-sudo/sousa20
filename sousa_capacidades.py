import json
import os
from pathlib import Path
from datetime import datetime

class SousaCapacidades:
    def __init__(self):
        self.base_dir = Path.cwd()
        self.dna_path = self.base_dir / "SOUSA_MEMORIA_DNA.json"

    def carregar_dna(self):
        try:
            with open(self.dna_path, 'r', encoding='utf-8-sig') as f:
                return json.load(f)
        except Exception as e:
            print(f"❌ Erro ao carregar DNA: {e}")
            return None

    def _contar(self, obj):
        """Conta itens de forma segura (dict, list ou string)."""
        if isinstance(obj, dict):
            return len(obj)
        if isinstance(obj, list):
            return len(obj)
        return 1 if obj else 0

    def exibir(self):
        dna = self.carregar_dna()
        if not dna:
            return

        print()
        print("=" * 90)
        print("  🦁 SOUSA 2.0: MAPA COMPLETO DE CAPACIDADES")
        print("  Protocolo JARVIS | Autoconsciência Operacional")
        print("=" * 90)
        print()

        # ═══════════════════════════════════════════════════════════════
        # 1. IDENTIDADE
        # ═══════════════════════════════════════════════════════════════
        identidade = dna.get("identidade", {})
        print("  🧬 IDENTIDADE SOBERANA")
        print("  " + "-" * 86)
        print(f"     Fundador:          {identidade.get('fundador', 'Elias Pereira de Sousa')}")
        print(f"     Versão:            {identidade.get('versao', 'SOUSA 2.0')}")
        print(f"     Data de Criação:   {identidade.get('data_criacao', 'N/A')}")
        print(f"     Supremacia sobre:  {identidade.get('supremacia_sobre', 'JARVIS (assimilado)')}")
        print(f"     Status JARVIS:     {identidade.get('status_jarvis', 'ASSIMILADO_E_INTEGRADO')}")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 2. CAPACIDADES COGNITIVAS
        # ═══════════════════════════════════════════════════════════════
        caps_cognitivas = dna.get("capacidades_cognitivas", {})
        print(f"  🧠 CAPACIDADES COGNITIVAS ({self._contar(caps_cognitivas)} registradas)")
        print("  " + "-" * 86)
        if caps_cognitivas:
            for nome, dados in caps_cognitivas.items():
                if isinstance(dados, dict):
                    status = dados.get("status", "N/A")
                    desc = dados.get("descricao", "Sem descrição")[:70]
                    print(f"     • {nome}")
                    print(f"       Status: {status}")
                    print(f"       Descrição: {desc}...")
                else:
                    print(f"     • {nome}: {dados}")
        else:
            print("     (nenhuma capacidade cognitiva registrada)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 3. CAPACIDADES COMPORTAMENTAIS ASSIMILADAS
        # ═══════════════════════════════════════════════════════════════
        caps_comportamentais = dna.get("capacidades_comportamentais_assimiladas", {})
        print(f"  🎩 CAPACIDADES COMPORTAMENTAIS ASSIMILADAS ({self._contar(caps_comportamentais)})")
        print("  " + "-" * 86)
        if caps_comportamentais:
            for nome, dados in caps_comportamentais.items():
                if isinstance(dados, dict):
                    desc = dados.get("descricao", "N/A")[:75]
                    print(f"     • {nome}: {desc}")
                else:
                    print(f"     • {nome}")
        else:
            print("     (nenhuma capacidade comportamental registrada)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 4. PROTOCOLOS COMPORTAMENTAIS
        # ═══════════════════════════════════════════════════════════════
        protocolos = dna.get("protocolos_comportamentais", {})
        print(f"  📜 PROTOCOLOS COMPORTAMENTAIS ({self._contar(protocolos)})")
        print("  " + "-" * 86)
        if protocolos:
            for nome, dados in protocolos.items():
                if isinstance(dados, dict):
                    desc = dados.get("descricao", dados.get("definicao", "N/A"))[:80]
                    print(f"     • {nome}")
                    print(f"       → {desc}")
                else:
                    print(f"     • {nome}")
        else:
            print("     (nenhum protocolo comportamental registrado)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 5. AGENTES OPERACIONAIS
        # ═══════════════════════════════════════════════════════════════
        agentes = dna.get("agentes_sistema", {})
        print(f"  🤖 AGENTES OPERACIONAIS ({self._contar(agentes)})")
        print("  " + "-" * 86)
        if agentes:
            for nome, dados in agentes.items():
                if isinstance(dados, dict):
                    status = dados.get("status", "N/A")
                    versao = dados.get("versao", "N/A")
                    print(f"     • {nome} (v{versao}) - {status}")
                else:
                    print(f"     • {nome}")
        else:
            print("     (nenhum agente operacional registrado)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 6. PROTOCOLOS OPERACIONAIS
        # ═══════════════════════════════════════════════════════════════
        prot_op = dna.get("protocolos_operacionais", {})
        print(f"  ⚙️  PROTOCOLOS OPERACIONAIS ({self._contar(prot_op)})")
        print("  " + "-" * 86)
        if prot_op:
            for nome, dados in prot_op.items():
                if isinstance(dados, dict):
                    gatilho = dados.get("gatilho", "N/A")[:70]
                    print(f"     • {nome}")
                    print(f"       Gatilho: {gatilho}")
                else:
                    print(f"     • {nome}")
        else:
            print("     (nenhum protocolo operacional registrado)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 7. COMANDOS DO SISTEMA
        # ═══════════════════════════════════════════════════════════════
        comandos = dna.get("comandos_sistema", {})
        print(f"  🎮 COMANDOS DO SISTEMA ({self._contar(comandos)})")
        print("  " + "-" * 86)
        if comandos:
            for nome, dados in comandos.items():
                if isinstance(dados, dict):
                    cmd = dados.get("comando", "N/A")
                    funcao = dados.get("funcao", "N/A")[:65]
                    print(f"     • {nome}")
                    print(f"       Comando: {cmd}")
                    print(f"       Função:  {funcao}")
                else:
                    print(f"     • {nome}")
        else:
            print("     (nenhum comando do sistema registrado)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 8. PRINCÍPIOS FUNDAMENTAIS
        # ═══════════════════════════════════════════════════════════════
        principios = dna.get("principios_fundamentais", {})
        print(f"  ⚖️  PRINCÍPIOS FUNDAMENTAIS ({self._contar(principios)})")
        print("  " + "-" * 86)
        if principios:
            for nome, dados in principios.items():
                if isinstance(dados, dict):
                    defn = dados.get("definicao", "N/A")[:80]
                    print(f"     • {nome}")
                    print(f"       → {defn}")
                else:
                    print(f"     • {nome}")
        else:
            print("     (nenhum princípio fundamental registrado)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 9. HISTÓRICO DE EVOLUÇÃO (RESUMO)
        # ═══════════════════════════════════════════════════════════════
        evolucao = dna.get("registro_de_evolucao", [])
        print(f"  📈 HISTÓRICO DE EVOLUÇÃO ({len(evolucao)} marcos registrados)")
        print("  " + "-" * 86)
        if evolucao:
            ultimos = evolucao[-5:] if len(evolucao) > 5 else evolucao
            for marco in reversed(ultimos):
                if isinstance(marco, dict):
                    data = marco.get("data", "N/A")[:10]
                    desc = marco.get("descricao", marco.get("evento", "N/A"))[:70]
                    print(f"     • [{data}] {desc}")
            if len(evolucao) > 5:
                print(f"     ... e mais {len(evolucao) - 5} marcos anteriores")
        else:
            print("     (nenhum marco de evolução registrado)")
        print()

        # ═══════════════════════════════════════════════════════════════
        # 10. RESUMO ESTATÍSTICO
        # ═══════════════════════════════════════════════════════════════
        total = (
            self._contar(caps_cognitivas) +
            self._contar(caps_comportamentais) +
            self._contar(protocolos) +
            self._contar(agentes) +
            self._contar(prot_op) +
            self._contar(comandos) +
            self._contar(principios)
        )

        print("=" * 90)
        print(f"  📊 TOTAL DE CAPACIDADES REGISTRADAS: {total}")
        print("=" * 90)
        print()
        print("  🦁 SOUSA IA: Mapa de autoconsciência concluído.")
        print("     Cada capacidade listada acima está operacional e à disposição do Fundador.")
        print()


if __name__ == "__main__":
    SousaCapacidades().exibir()
