"""
Sistema Rent-A-Car - Versão Simplificada
"""

from datetime import datetime

# Administradores
ADMINS = {
    "sergioafonsohs@gmail.com": "rentacar2026",
    "lcat140507@gmail.com": "rentacar2026"
}

def login():
    """Login: senha só para admins"""
    print("=" * 50)
    print("BEM-VINDO A RENT-A-CAR (PROJETO)")
    print("=" * 50)
    
    email = input("\nEmail: ").strip().lower()
    
    if email in ADMINS:
        senha = input("Senha: ").strip()
        if senha == ADMINS[email]:
            return {"email": email, "is_admin": True}
        print("✗ Senha incorreta!")
        return None
    else:
        return {"email": email, "is_admin": False}

def pedir_data(texto):
    """Pede data no formato DD-MM-YYYY"""
    while True:
        data_str = input(f"{texto} (DD-MM-YYYY, ex: 15-01-2025): ").strip()
        try:
            return datetime.strptime(data_str, "%d-%m-%Y")
        except:
            print("✗ Formato inválido! Use DD-MM-YYYY")

def efetuar_reserva():
    """Efetuar nova reserva"""
    print("\n" + "=" * 50)
    print("EFETUAR NOVA RESERVA")
    print("=" * 50)
    
    data_inicio = pedir_data("Data de início")
    data_fim = pedir_data("Data de fim")
    
    if data_fim <= data_inicio:
        print("✗ Data fim deve ser posterior à data início!")
        return None
    
    print(f"\n✓ Reserva: {data_inicio.strftime('%d-%m-%Y')} até {data_fim.strftime('%d-%m-%Y')}")
    return {"inicio": data_inicio, "fim": data_fim}

if __name__ == "__main__":
    user = login()
    if user:
        print(f"\n✓ Login: {user['email']} ({'Admin' if user['is_admin'] else 'Cliente'})")

