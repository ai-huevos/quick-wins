from typing import Dict, Any, Optional

class WhatsAppHandler:
    """
    Handlers for incoming WhatsApp Webhooks (Kapso).
    Maintains simulated conversation state.
    """
    
    def __init__(self):
        # In-memory state for prototype. 
        # In production, use Redis or DB.
        self.user_states: Dict[str, Dict[str, Any]] = {}

    def process_webhook(self, payload: Dict[str, Any]) -> str:
        """
        Process incoming webhook from Kapso.
        Returns the text response to send back to the user.
        """
        msg = payload.get("message", {})
        text = msg.get("text", "")
        if isinstance(text, dict): text = text.get("body", "")
        
        sender = payload.get("from")
        
        # Initialize User State
        if sender not in self.user_states:
            self.user_states[sender] = {"state": "IDLE", "data": {}}
        
        state = self.user_states[sender]["state"]
        response = ""
        
        # --- BOT LOGIC STATE MACHINE ---
        
        if state == "IDLE":
            if "reportar ausencia" in text.lower():
                response = "Entendido (Reportar Ausencia). Por favor, indica la FECHA de la ausencia (Ej: Mañana, 5 de Feb)."
                self.user_states[sender]["state"] = "ASKING_DATE"
            elif "ver horario" in text.lower():
                response = "📅 *Tu Horario Semanal:* \nLunes: 08:00-16:00\nMartes: OFF\n..."
            elif "confirmar" in text.lower():
                 response = "✅ Gracias. Hemos confirmado tu recepción del horario."
            else:
                response = "Hola! Soy el asistente de horarios. Comandos disponibles:\n- 'Ver horario'\n- 'Reportar ausencia'\n- 'Confirmar' (recepción)"
                
        elif state == "ASKING_DATE":
            self.user_states[sender]["data"]["date"] = text
            response = "Gracias. ¿Cuál es el MOTIVO? (Ej: Enfermedad, Trámite personal)"
            self.user_states[sender]["state"] = "ASKING_REASON"
            
        elif state == "ASKING_REASON":
            reason = text
            date = self.user_states[sender]["data"].get("date")
            
            # Logic: Notify Manager (Here we just return the string to be logged/sent)
            # In real system, this would call another service.
            
            response = f"✅ Registrado. He notificado a tu supervisor sobre tu ausencia para el {date}.\nRecupérate pronto."
            self.user_states[sender]["state"] = "IDLE"
            self.user_states[sender]["data"] = {} # Reset
            
        return response
