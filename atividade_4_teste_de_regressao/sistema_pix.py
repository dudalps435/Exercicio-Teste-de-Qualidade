def transferir_pix_v2(saldo_conta, valor_transferencia, limite_diario):
    # NOVA REGRA: Verifica o limite diário primeiro
    if valor_transferencia > limite_diario:
        return "Erro: Limite diário excedido"
        
    # REGRAS ANTIGAS: O desenvolvedor mexeu aqui sem querer!
    if valor_transferencia <= 0: # <--- Aqui estava o erro, o ideal seria <= 0 não < 0
        return "Erro: Valor inválido"
    
    if valor_transferencia > saldo_conta:
        return "Erro: Saldo insuficiente"
        
    return "Sucesso: Transferência realizada"

# --- BATERIA DE TESTES DE REGRESSÃO ---
print("--- Rodando Testes Antigos ---")
print("Teste 1 (Pix Válido):", transferir_pix_v2(500, 100, 1000)) # Esperado: Sucesso
print("Teste 2 (Sem Saldo) :", transferir_pix_v2(50, 200, 1000))  # Esperado: Erro: Saldo insuficiente
print("Teste 3 (Valor Zero):", transferir_pix_v2(100, 0, 1000))   # Esperado: Erro: Valor inválido

print("\n--- Rodando Teste Novo (Limite Diário) ---")
print("Teste 4 (Acima Limite):", transferir_pix_v2(5000, 1500, 1000)) # Esperado: Erro: Limite diário excedido

#O bug foi ele nãp ter colocar = no if valor_transferencia <= 0, então quando o valor era 0
#  ele não entrava nesse if e passava para o próximo if que era saldo insuficiente, então ele
#  retornava saldo insuficiente quando na verdade deveria retornar valor inválido.

#É crucial ter teste automatizado para que quando o desenvolvedor fizer alterações no código,
#  ele possa rodar os testes e ver se alguma funcionalidade antiga foi quebrada.
#  Isso é chamado de teste de regressão.
