
from datetime import datetime, timezone, timedelta
from enum import Enum
BRASILIA_TZ = timezone(timedelta(hours=-3))
class Disponibilidade(Enum):
    DESKTOP_POSSIVEL = "desktop_possivel"
    DESKTOP_DISPONIVEL = "desktop_disponivel"
    APENAS_SMARTPHONE = "apenas_smartphone"
class ScheduleAwareness:
    @staticmethod
    def agora_brasilia(): return datetime.now(BRASILIA_TZ)
    @staticmethod
    def dia_semana(): return ["segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo"][ScheduleAwareness.agora_brasilia().weekday()]
    @staticmethod
    def hora_atual(): return ScheduleAwareness.agora_brasilia().hour
    @classmethod
    def detectar_disponibilidade(cls):
        dia, hora = cls.dia_semana(), cls.hora_atual()
        if dia == "sabado": return Disponibilidade.APENAS_SMARTPHONE
        if dia == "domingo": return Disponibilidade.DESKTOP_DISPONIVEL if 6 <= hora < 18 else Disponibilidade.APENAS_SMARTPHONE
        if dia in ["segunda", "terca", "quarta", "quinta", "sexta"]: return Disponibilidade.DESKTOP_POSSIVEL if 6 <= hora < 12 else Disponibilidade.APENAS_SMARTPHONE
        return Disponibilidade.APENAS_SMARTPHONE
    @classmethod
    def modo_operacional(cls):
        disp = cls.detectar_disponibilidade()
        if disp == Disponibilidade.DESKTOP_DISPONIVEL: return "FULL"
        elif disp == Disponibilidade.DESKTOP_POSSIVEL: return "BURST"
        else: return "MOBILE"
SCHEDULE = ScheduleAwareness()
