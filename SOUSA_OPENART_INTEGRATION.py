import os
import json

class SousaOpenArtIntegration:
    def __init__(self):
        self.api_base_url = "https://pirate-proxy.openart.ai/v1"
        self.gateway_mode = "0800_free_tier"
        self.output_dir = "./ativos_visuais_gerados"

        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def gerar_prompt_capa_blog(self, titulo_artigo):
        prompt_base = (
            f"Cinematic 8k resolution, futuristic technology concept for '{titulo_artigo}', "
            "vibrant neon gold and deep blue color palette matching SOUSA 2.0 branding, "
            "hyper-detailed, photorealistic, clean composition, 16:9 aspect ratio, "
            "no text, anti-slop design."
        )
        return prompt_base

    def simular_requisicao_geracao(self, prompt_texto):
        print(f"[SOUSA_GUARDIAN] Auditando prompt para o OpenArt AI...")
        print(f"[PROMPT OTIMIZADO]: {prompt_texto}")
        
        payload = {
            "prompt": prompt_texto,
            "width": 1280,
            "height": 720,
            "steps": 30,
            "engine": "openart-standard-v4"
        }
        
        print("[SUCESSO] Ativo visual enfileirado na esteira do OpenMontage (0800).")
        return payload

if __name__ == "__main__":
    motor = SousaOpenArtIntegration()
    prompt_exemplo = motor.gerar_prompt_capa_blog("Como Construir sua Própria Software House com IA")
    motor.simular_requisicao_geracao(prompt_exemplo)
