import json
import sys
import time
from datetime import datetime
import os

# Simulating the Kapso Payload Structure found in message_parser.py
def create_kapso_payload(text, from_number="+59170000001", conversation_id="conv_123"):
    return {
        "event": "message.received",
        "conversation_id": conversation_id,
        "from": from_number,
        "message": {
            "type": "text",
            "text": text,  # Can be string or object {"body": text}
            "timestamp": datetime.now().isoformat()
        },
        "metadata": {
            "org_id": "bolivia_foods"
        }
    }

# Mock State Database (In-Memory for this script)
# Structure: { phone_number: { "state": "IDLE", "data": {} } }
user_states = {}

def process_message(payload):
    msg = payload.get("message", {})
    text = msg.get("text", "")
    if isinstance(text, dict): text = text.get("body", "")
    
    sender = payload.get("from")
    
    # Get current state
    if sender not in user_states:
        user_states[sender] = {"state": "IDLE", "data": {}}
    
    state = user_states[sender]["state"]
    response = ""
    
    print(f"\n[INCOMING] From {sender}: {text}")
    print(f"[DEBUG] Current State: {state}")
    
    # --- BOT LOGIC STATE MACHINE ---
    
    if state == "IDLE":
        if "reportar ausencia" in text.lower():
            response = "Entendido (Reportar Ausencia). Por favor, indica la FECHA de la ausencia (Ej: Mañana, 5 de Feb)."
            user_states[sender]["state"] = "ASKING_DATE"
        elif "ver horario" in text.lower():
            response = "📅 *Tu Horario Semanal:* \nLunes: 08:00-16:00\nMartes: OFF\n..."
        elif "confirmar" in text.lower():
             response = "✅ Gracias. Hemos confirmado tu recepción del horario."
        else:
            response = "Hola! Soy el asistente de horarios. Comandos disponibles:\n- 'Ver horario'\n- 'Reportar ausencia'\n- 'Confirmar' (recepción)"
            
    elif state == "ASKING_DATE":
        user_states[sender]["data"]["date"] = text
        response = "Gracias. ¿Cuál es el MOTIVO? (Ej: Enfermedad, Trámite personal)"
        user_states[sender]["state"] = "ASKING_REASON"
        
    elif state == "ASKING_REASON":
        reason = text
        date = user_states[sender]["data"].get("date")
        
        # Logic: Notify Manager (Simulated)
        print(f"\n>>> 🔔 MANAGER ALERT: {sender} reporting absence for {date}. Reason: {reason} <<<")
        
        response = f"✅ Registrado. He notificado a tu supervisor sobre tu ausencia para el {date}.\nRecupérate pronto."
        user_states[sender]["state"] = "IDLE"
        user_states[sender]["data"] = {} # Reset
        
    # --- SIMULATE WAIT ---
    time.sleep(0.5)
    print(f"[BOT] {response}")

def main():
    print("--- WhatsApp Bot CLI Simulator (Kapso Format) ---")
    print("Type a message to simulate an incoming webhook. Type 'exit' to quit.\n")
    
    while True:
        try:
            user_input = input("You > ")
            if user_input.lower() in ["exit", "quit"]:
                break
            
            # Simulate Webhook
            payload = create_kapso_payload(user_input)
            process_message(payload)
            
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()
