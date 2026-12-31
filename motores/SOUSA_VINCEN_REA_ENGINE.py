"""
SOUSA_VINCEN_REA_ENGINE.py (v2.1)
Motor Clean-Room do Super Agente Vincen AI conectado ao FreeLLMAPI (porta 31415).
Opera os 11 super agentes sob a Regra 0800 (custo zero) e governanca SOUSA_GUARDIAN.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
import hashlib
import json
from urllib import error, request

FREELLMAPI_URL = "http://127.0.0.1:31415/v1/chat/completions"

SUPER_AGENT_ROUTES: Dict[str, List[str]] = {
    "site":          ["sousa-perplexity-clone", "ui-ux-pro-max", "sousa-qoder", "sousa-site-publisher"],
    "slides":        ["sousa-perplexity-clone", "sousa-genora-rea", "sousa-vector-designer", "pptx_builder"],
    "documento":     ["sousa-perplexity-clone", "sousa-genora-rea", "pdf_builder"],
    "video":         ["yt-script", "hyperframes", "openmontage"],
    "imagem":        ["ui-ux-pro-max", "sousa-vector-designer"],
    "musica":        ["sousa-guardian-audio", "music_0800_gen", "ffmpeg_master"],
    "efeito_sonoro": ["sfx_0800_gen", "ffmpeg_master"],
    "podcast":       ["sousa-perplexity-clone", "clausula-petrea-voz-global-pro", "voz_mestre_elias"],
    "pesquisa":      ["sousa-perplexity-clone", "sousa-genora-rea"],
    "codigo":        ["sousa-qoder", "studio-android", "claudex-loop"],
    "notas_reuniao": ["sousa-zapia-rea", "sousa-mybrain-rea"],
}

MODEL_ROUTER_0800: Dict[str, str] = {
    "triagem":       "auto-free-31415",
    "pesquisa":      "auto-free-31415",
    "codigo":        "auto-free-31415",
    "midia":         "auto-free-31415",
    "voz_audio":     "auto-free-31415",
    "notas_reuniao": "auto-free-31415",
}

BRAND_TOKENS: Dict[str, str] = {
    "primary_blue": "#0A1642",
    "accent_gold":  "#FFD700",
    "background":   "#FFFFFF",
}


@dataclass
class DeliverableBlock:
    block_id: str
    kind: str
    content: str
    model_used: str = "auto-free-31415"
    sources: List[str] = field(default_factory=list)
    version: int = 1


@dataclass
class SousaVincenSuperAgent:
    prompt: str
    agent_type: str
    gateway_url: str = FREELLMAPI_URL
    model: str = "auto-free-31415"
    timeout_sec: int = 45
    blocks: Dict[str, DeliverableBlock] = field(default_factory=dict)
    cost_usd: float = 0.0

    def enforce_zero_cost(self) -> None:
        if self.cost_usd > 0.0:
            raise RuntimeError("HARD-STOP SOUSA_GUARDIAN: Custo acima de R$ 0,00 bloqueado (Regra 0800).")

    def dispatch(self) -> List[str]:
        self.enforce_zero_cost()
        return SUPER_AGENT_ROUTES.get(self.agent_type, ["sousa-perplexity-clone", "sousa-qoder"])

    def call_freellmapi(self, task_prompt: str, system_prompt: str) -> tuple[str, str]:
        self.enforce_zero_cost()
        payload = {
            "model": self.model,
            "temperature": 0.4,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": task_prompt},
            ],
        }
        body = json.dumps(payload).encode("utf-8")
        req = request.Request(
            self.gateway_url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=self.timeout_sec) as resp:
                raw_resp = resp.read().decode("utf-8")
                parsed = json.loads(raw_resp)
                content = parsed["choices"][0]["message"]["content"].strip()
                used_model = parsed.get("model", self.model)
                return content, used_model
        except (error.URLError, error.HTTPError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
            fallback = (
                f"[OFFLINE_31415_FALLBACK] Gateway indisponivel ({exc}). "
                f"Rascunho local preparado para '{self.agent_type}': {task_prompt}"
            )
            return fallback, "offline-local-fallback"

    def generate_block_from_freellmapi(
        self,
        block_id: str,
        kind: str,
        instruction: str,
        sources: Optional[List[str]] = None,
    ) -> DeliverableBlock:
        system_msg = (
            f"Voce e um agente especializado do ecossistema SOUSA 2.0 ({self.agent_type}). "
            f"Responda em portugues brasileiro de forma objetiva, util e sem custos pagos."
        )
        content, used_model = self.call_freellmapi(instruction, system_msg)
        block = DeliverableBlock(
            block_id=block_id,
            kind=kind,
            content=content,
            model_used=used_model,
            sources=sources or [],
        )
        self.blocks[block_id] = block
        return block

    def edit_in_place(self, block_id: str, new_content: str) -> DeliverableBlock:
        if block_id not in self.blocks:
            raise KeyError(f"Bloco '{block_id}' nao encontrado no projeto.")
        block = self.blocks[block_id]
        block.content = new_content
        block.version += 1
        return block

    def export_manifest(self) -> str:
        self.enforce_zero_cost()
        payload = {
            "engine": "SOUSA_VINCEN_REA_v2.1",
            "gateway_url": self.gateway_url,
            "governance": "SOUSA_GUARDIAN_0.01%",
            "cost_brl": 0.00,
            "prompt": self.prompt,
            "agent_type": self.agent_type,
            "pipeline": self.dispatch(),
            "model_router": MODEL_ROUTER_0800,
            "brand_tokens": BRAND_TOKENS,
            "blocks": {k: vars(v) for k, v in self.blocks.items()},
        }
        raw = json.dumps(payload, ensure_ascii=False, indent=2)
        sha256 = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
        return f"// SHA256: {sha256}\n{raw}"


if __name__ == "__main__":
    agent = SousaVincenSuperAgent(
        prompt="Criar roteiro curto sobre o radio nos anos 80 para o Sousa 20 Cronos",
        agent_type="podcast",
    )
    agent.generate_block_from_freellmapi(
        block_id="abertura",
        kind="podcast_seg",
        instruction="Escreva uma abertura impactante de 30 segundos sobre o radio dos anos 80.",
    )
    print(agent.export_manifest())
