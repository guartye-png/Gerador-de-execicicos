import random
import os
from datetime import datetime

# ─────────────────────────────────────────────
#  GERAÇÃO DE NÚMEROS
# ─────────────────────────────────────────────
def gerar_numeros(op, nivel):
    if op == 1:   # Adição
        if nivel == 1: return [random.randint(100, 999),  random.randint(100, 999)]
        if nivel == 2: return [random.randint(1000, 9999), random.randint(100, 999)]
        return           [random.randint(1000, 9999), random.randint(1000, 9999)]

    elif op == 2: # Subtração
        if nivel == 1:
            n1 = random.randint(100, 999)
            return [n1, random.randint(10, n1)]
        elif nivel == 2:
            n1 = random.randint(1000, 9999)
            return [n1, random.randint(100, n1)]
        else:
            n1 = random.choice([3030,4020,5050,6040,7030,8020,9050])
            return [n1, random.randint(1000, n1-1)]

    elif op == 3: # Multiplicação
        if nivel == 1: return [random.randint(10, 99),   random.randint(2, 9)]
        if nivel == 2: return [random.randint(100, 999),  random.randint(2, 9)]
        return           [random.randint(100, 299), random.randint(11, 39)]

    elif op == 4: # Divisão
        if nivel == 1:
            d = random.randint(3, 9);   q = random.randint(12, 85)
        elif nivel == 2:
            d = random.randint(11, 19); q = random.randint(15, 60)
        else:
            d = random.randint(21, 49); q = random.randint(20, 99)
        return [(d * q) + random.randint(0, d-1), d]


# ─────────────────────────────────────────────
#  HTML — FOLHA VERTICAL (conta empilhada)
# ─────────────────────────────────────────────
def criar_layout_html(exercicios, operacao, nivel, gabarito):
    cor_op = {
        "Adição":        ("#2563eb", "#dbeafe", "➕"),
        "Subtração":     ("#dc2626", "#fee2e2", "➖"),
        "Multiplicação": ("#7c3aed", "#ede9fe", "✖"),
        "Divisão":       ("#059669", "#d1fae5", "➗"),
    }
    cor, cor_leve, icone = cor_op.get(operacao, ("#1e3a8a", "#e0e7ff", "🔢"))

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Exercícios de {operacao}</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ font-family: 'Nunito', Arial, sans-serif; background: #f8fafc; color: #1e293b; padding: 32px 40px; }}

        .header {{
            display: flex; align-items: center; justify-content: space-between;
            background: {cor}; color: #fff; border-radius: 16px; padding: 20px 28px; margin-bottom: 28px;
        }}
        .header-left {{ display: flex; align-items: center; gap: 14px; }}
        .header-icon {{ font-size: 36px; background: rgba(255,255,255,.18); border-radius: 12px;
                        width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; }}
        .header-title {{ font-size: 22pt; font-weight: 900; letter-spacing: -0.5px; }}
        .header-sub   {{ font-size: 11pt; opacity: .82; font-weight: 600; margin-top: 2px; }}
        .badge-nivel  {{ background: rgba(255,255,255,.22); border: 2px solid rgba(255,255,255,.45);
                         border-radius: 999px; padding: 6px 18px; font-size: 11pt; font-weight: 800; }}

        .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 32px; }}

        .box {{
            background: #fff; border: 2px solid {cor_leve}; border-radius: 14px;
            padding: 18px 16px 24px; min-height: 200px; page-break-inside: avoid;
            display: flex; flex-direction: column; align-items: center;
        }}
        .q-num {{ align-self: flex-start; background: {cor_leve}; color: {cor};
                  font-size: 9pt; font-weight: 800; border-radius: 999px;
                  padding: 2px 10px; margin-bottom: 14px; letter-spacing: .5px; }}

        /* Conta vertical */
        .math-block {{ font-family: 'Courier New', monospace; font-size: 26pt; font-weight: 700;
                       text-align: right; width: 140px; color: #0f172a; line-height: 1.5; }}
        .math-op    {{ color: {cor}; }}
        .math-line  {{ border-top: 3px solid #0f172a; margin-top: 6px; padding-top: 6px; }}
        .math-blank {{ color: transparent; user-select: none; }}

        /* ── Divisão — caixinha brasileira GRANDE ── */
        .div-wrap {{
            margin-top: 16px;
            display: inline-flex;
            align-items: stretch;
            font-family: 'Courier New', monospace;
            font-size: 30pt;          /* fonte maior */
            font-weight: 700;
            color: #0f172a;
            line-height: 1.3;
        }}
        .div-dividendo {{
            padding: 6px 14px 6px 6px;
            border-right: 4px solid #0f172a;
            white-space: nowrap;
        }}
        .div-right {{
            display: flex;
            flex-direction: column;
        }}
        .div-divisor {{
            padding: 6px 18px 6px 14px;
            border-bottom: 4px solid #0f172a;
            white-space: nowrap;
            min-width: 80px;          /* caixa mais larga */
        }}
        .div-quociente {{
            padding: 8px 18px 6px 14px;
            min-height: 48px;         /* espaço generoso para resposta */
            color: transparent;
            user-select: none;
        }}

        /* Gabarito */
        .page-break {{ page-break-before: always; }}
        .gab-header {{ display: flex; align-items: center; gap: 12px; background: #0f172a; color: #fff;
                       border-radius: 16px; padding: 16px 24px; margin-bottom: 22px; }}
        .gab-icon  {{ font-size: 26px; }}
        .gab-title {{ font-size: 18pt; font-weight: 900; }}
        .gab-sub   {{ font-size: 10pt; opacity: .65; font-weight: 600; }}
        table.gabarito {{ width: 100%; border-collapse: collapse; background: #fff;
                          border-radius: 12px; overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,.06); }}
        table.gabarito th {{ background: #1e293b; color: #e2e8f0; padding: 12px 16px;
                             text-align: left; font-size: 10pt; font-weight: 700; text-transform: uppercase; }}
        table.gabarito td {{ padding: 11px 16px; border-bottom: 1px solid #f1f5f9; font-size: 11pt; }}
        table.gabarito tr:last-child td {{ border-bottom: none; }}
        table.gabarito tr:nth-child(even) td {{ background: #f8fafc; }}
        .q-badge {{ background: {cor_leve}; color: {cor}; font-weight: 800; border-radius: 6px; padding: 2px 8px; font-size: 10pt; }}
        .res-val  {{ font-weight: 800; color: #059669; font-size: 12pt; }}
        .footer   {{ text-align: center; font-size: 9pt; color: #94a3b8; margin-top: 28px;
                     padding-top: 12px; border-top: 1px solid #e2e8f0; }}
        @media print {{ body {{ background: #fff; padding: 20px; }} .box {{ border-color: #cbd5e1 !important; }} }}
    </style>
</head>
<body>
    <div class="header">
        <div class="header-left">
            <div class="header-icon">{icone}</div>
            <div>
                <div class="header-title">Exercícios de {operacao}</div>
                <div class="header-sub">{len(exercicios)} questões para resolver</div>
            </div>
        </div>
        <div class="badge-nivel">{nivel}</div>
    </div>
    <div class="grid">
"""
    for q in exercicios:
        html += f'    <div class="box">\n        <div class="q-num">{q["id"]}</div>\n'
        if operacao != "Divisão":
            blank = "&nbsp;" * (max(len(str(q["n1"])), len(str(q["n2"]))) + 2)
            html += f'''        <div class="math-block">
            &nbsp;&nbsp;&nbsp;&nbsp;{q["n1"]}<br>
            <span class="math-op">{q["op"]}</span>&nbsp;{q["n2"]}
            <div class="math-line"><span class="math-blank">{blank}</span></div>
        </div>\n'''
        else:
            blank_q = "&nbsp;" * (len(str(q["n2"])) + 3)
            html += f'''        <div class="div-wrap">
            <div class="div-dividendo">{q["n1"]}</div>
            <div class="div-right">
                <div class="div-divisor">{q["n2"]}</div>
                <div class="div-quociente">{blank_q}</div>
            </div>
        </div>\n'''
        html += '    </div>\n'

    html += f"""
    </div>
    <div class="page-break"></div>
    <div class="gab-header">
        <div class="gab-icon">✅</div>
        <div><div class="gab-title">Gabarito</div>
        <div class="gab-sub">{operacao} · {nivel} · {len(gabarito)} questões</div></div>
    </div>
    <table class="gabarito">
        <thead><tr>
            <th style="width:12%">Questão</th>
            <th style="width:44%">Operação</th>
            <th style="width:44%">Resposta</th>
        </tr></thead>
        <tbody>
"""
    for g in gabarito:
        html += f'        <tr><td><span class="q-badge">{g["id"]}</span></td><td>{g["op"]}</td><td><span class="res-val">{g["res"]}</span></td></tr>\n'
    html += f"""        </tbody>
    </table>
    <div class="footer">Gerado automaticamente · Atividade de Matemática · {operacao} ({nivel})</div>
</body></html>"""
    return html


# ─────────────────────────────────────────────
#  HTML — FOLHA HORIZONTAL (copiar no caderno)
# ─────────────────────────────────────────────
def criar_layout_horizontal(exercicios_mix, nivel_label, gabarito_mix):
    """Formato 180÷8=___ para copiar no caderno."""
    sinais_display = {1:"+ ", 2:"− ", 3:"× ", 4:"÷ "}

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Contas para Copiar</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ font-family: 'Nunito', Arial, sans-serif; background: #f8fafc; color: #1e293b; padding: 32px 40px; }}

        .header {{
            display: flex; align-items: center; justify-content: space-between;
            background: linear-gradient(135deg,#1e40af,#7c3aed);
            color: #fff; border-radius: 16px; padding: 20px 28px; margin-bottom: 28px;
        }}
        .header-left {{ display: flex; align-items: center; gap: 14px; }}
        .header-icon {{ font-size: 36px; background: rgba(255,255,255,.18); border-radius: 12px;
                        width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; }}
        .header-title {{ font-size: 22pt; font-weight: 900; }}
        .header-sub   {{ font-size: 11pt; opacity: .82; font-weight: 600; margin-top: 2px; }}
        .badge-nivel  {{ background: rgba(255,255,255,.22); border: 2px solid rgba(255,255,255,.45);
                         border-radius: 999px; padding: 6px 18px; font-size: 11pt; font-weight: 800; }}

        .instrucao {{
            background: #eff6ff; border-left: 5px solid #2563eb; border-radius: 8px;
            padding: 12px 18px; margin-bottom: 24px; font-size: 11pt; color: #1e40af; font-weight: 700;
        }}

        /* Grade de contas horizontais */
        .grid-h {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 14px 28px;
            margin-bottom: 32px;
        }}

        .conta-linha {{
            display: flex;
            align-items: center;
            gap: 0;
            page-break-inside: avoid;
            padding: 10px 0 8px;
            border-bottom: 2px dashed #e2e8f0;
        }}
        .q-num-h {{
            background: #f1f5f9; color: #64748b;
            font-size: 8pt; font-weight: 800; border-radius: 6px;
            padding: 2px 7px; margin-right: 10px; white-space: nowrap;
            letter-spacing: .3px;
        }}
        .conta-expr {{
            font-family: 'Courier New', monospace;
            font-size: 20pt;
            font-weight: 700;
            color: #0f172a;
            white-space: nowrap;
            letter-spacing: 1px;
        }}
        .sinal-add {{ color: #2563eb; }}
        .sinal-sub {{ color: #dc2626; }}
        .sinal-mul {{ color: #7c3aed; }}
        .sinal-div {{ color: #059669; }}
        .igual     {{ color: #64748b; margin: 0 4px; }}
        .linha-res {{
            display: inline-block;
            width: 90px;
            border-bottom: 3px solid #0f172a;
            vertical-align: bottom;
            margin-bottom: 3px;
        }}

        /* Gabarito */
        .page-break {{ page-break-before: always; }}
        .gab-header {{ display: flex; align-items: center; gap: 12px; background: #0f172a; color: #fff;
                       border-radius: 16px; padding: 16px 24px; margin-bottom: 22px; }}
        .gab-icon  {{ font-size: 26px; }}
        .gab-title {{ font-size: 18pt; font-weight: 900; }}
        .gab-sub   {{ font-size: 10pt; opacity: .65; font-weight: 600; }}

        .grid-gab {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 10px 20px;
        }}
        .gab-item {{
            background: #fff;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            padding: 10px 14px;
            display: flex; align-items: center; gap: 10px;
        }}
        .gab-badge {{ font-size: 8pt; font-weight: 800; color: #64748b;
                      background: #f1f5f9; border-radius: 5px; padding: 2px 6px; white-space: nowrap; }}
        .gab-expr  {{ font-family: 'Courier New', monospace; font-size: 11pt; color: #374151; }}
        .gab-res   {{ font-family: 'Courier New', monospace; font-size: 12pt; font-weight: 800; color: #059669; margin-left: auto; }}

        .footer    {{ text-align: center; font-size: 9pt; color: #94a3b8; margin-top: 28px;
                      padding-top: 12px; border-top: 1px solid #e2e8f0; }}
        @media print {{ body {{ background: #fff; padding: 20px; }} }}
    </style>
</head>
<body>
    <div class="header">
        <div class="header-left">
            <div class="header-icon">📝</div>
            <div>
                <div class="header-title">Contas Mistas</div>
                <div class="header-sub">{len(exercicios_mix)} operações para copiar no caderno</div>
            </div>
        </div>
        <div class="badge-nivel">{nivel_label}</div>
    </div>

    <div class="instrucao">
        ✏️ Copie cada conta no caderno e resolva!
    </div>

    <div class="grid-h">
"""
    classe_sinal = {1:"sinal-add", 2:"sinal-sub", 3:"sinal-mul", 4:"sinal-div"}
    simbolo      = {1:"+", 2:"−", 3:"×", 4:"÷"}

    for q in exercicios_mix:
        op  = q["op_num"]
        cs  = classe_sinal[op]
        sym = simbolo[op]
        html += f'''    <div class="conta-linha">
        <span class="q-num-h">{q["id"]}</span>
        <span class="conta-expr">{q["n1"]}&nbsp;<span class="{cs}">{sym}</span>&nbsp;{q["n2"]}&nbsp;<span class="igual">=</span>&nbsp;<span class="linha-res">&nbsp;</span></span>
    </div>
'''

    html += f"""
    </div>

    <div class="page-break"></div>

    <div class="gab-header">
        <div class="gab-icon">✅</div>
        <div><div class="gab-title">Gabarito</div>
        <div class="gab-sub">Contas Mistas · {nivel_label} · {len(gabarito_mix)} questões</div></div>
    </div>

    <div class="grid-gab">
"""
    for g in gabarito_mix:
        html += f'    <div class="gab-item"><span class="gab-badge">{g["id"]}</span><span class="gab-expr">{g["op"]}</span><span class="gab-res">{g["res"]}</span></div>\n'

    html += f"""
    </div>
    <div class="footer">Gerado automaticamente · Atividade de Matemática · Contas Mistas ({nivel_label})</div>
</body></html>"""
    return html


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
def main():
    print("=" * 54)
    print("   📐  GERADOR DE ATIVIDADES DE MATEMÁTICA")
    print("=" * 54)

    print("""
  TIPO DE FOLHA:
  [1] Adição         (conta empilhada)
  [2] Subtração      (conta empilhada)
  [3] Multiplicação  (conta empilhada)
  [4] Divisão        (caixinha)
  [5] Contas Mistas  (formato para copiar no caderno)
""")
    while True:
        try:
            op = int(input("  Escolha (1-5): "))
            if op in [1,2,3,4,5]: break
            print("  ⚠ Escolha de 1 a 5.")
        except ValueError:
            print("  ⚠ Digite um número.")

    print("\n  [1] Fácil\n  [2] Médio\n  [3] Difícil")
    while True:
        try:
            nivel = int(input("  Nível (1-3): "))
            if nivel in [1,2,3]: break
            print("  ⚠ Escolha de 1 a 3.")
        except ValueError:
            print("  ⚠ Digite um número.")

    while True:
        try:
            qtd = int(input("\n  Quantos exercícios? (ex: 6, 9, 12, 20): "))
            if qtd > 0: break
            print("  ⚠ Deve ser maior que zero.")
        except ValueError:
            print("  ⚠ Digite um número inteiro.")

    nomes_ops    = {1:"Adição", 2:"Subtração", 3:"Multiplicação", 4:"Divisão"}
    nomes_niveis = {1:"Fácil",  2:"Médio",     3:"Difícil"}
    nomes_arq    = {1:"adicao", 2:"subtracao", 3:"multiplicacao", 4:"divisao", 5:"mistas"}
    sinais       = {1:"+",      2:"−",         3:"×",             4:"÷"}

    timestamp  = datetime.now().strftime("%Y%m%d_%H%M%S")
    pasta      = os.path.dirname(os.path.abspath(__file__))
    nivel_label= nomes_niveis[nivel]
    nivel_slug = nivel_label.lower().replace("á","a").replace("é","e").replace("í","i")

    # ── Contas Mistas ──────────────────────────
    if op == 5:
        exercicios_mix, gabarito_mix, usadas = [], [], set()
        ops_disponiveis = [1, 2, 3, 4]
        i = 1
        tentativas = 0
        while i <= qtd:
            tentativas += 1
            if tentativas > 10000:
                print("  ⚠ Não foi possível gerar combinações únicas suficientes.")
                break
            op_sorteado = ops_disponiveis[(i - 1) % 4]  # alterna as 4 ops em sequência
            n1, n2 = gerar_numeros(op_sorteado, nivel)
            chave = f"{op_sorteado}_{n1}_{n2}"
            if chave in usadas:
                continue
            usadas.add(chave)

            id_q = f"Q{i:02d}"
            exercicios_mix.append({"id": id_q, "n1": n1, "n2": n2,
                                   "op_num": op_sorteado, "op_sym": sinais[op_sorteado]})

            if   op_sorteado == 1: res = str(n1 + n2)
            elif op_sorteado == 2: res = str(n1 - n2)
            elif op_sorteado == 3: res = str(n1 * n2)
            else:
                q_val, r = divmod(n1, n2)
                res = f"{q_val} (r.{r})" if r > 0 else f"{q_val}"

            gabarito_mix.append({"id": id_q,
                                 "op": f"{n1} {sinais[op_sorteado]} {n2} =",
                                 "res": res})
            i += 1

        html = criar_layout_horizontal(exercicios_mix, nivel_label, gabarito_mix)
        nome_arquivo = f"exercicios_mistas_{nivel_slug}_{timestamp}.html"

    # ── Operação única ─────────────────────────
    else:
        exercicios, gabarito, usadas = [], [], set()
        i = 1
        tentativas = 0
        while i <= qtd:
            tentativas += 1
            if tentativas > 5000:
                print("  ⚠ Não foi possível gerar combinações únicas suficientes.")
                break
            n1, n2 = gerar_numeros(op, nivel)
            chave = f"{n1}_{n2}"
            if chave in usadas:
                continue
            usadas.add(chave)

            id_q = f"Q{i:02d}"
            exercicios.append({"id": id_q, "n1": n1, "n2": n2, "op": sinais[op]})

            if   op == 1: res = str(n1 + n2)
            elif op == 2: res = str(n1 - n2)
            elif op == 3: res = str(n1 * n2)
            else:
                q_val, r = divmod(n1, n2)
                res = f"{q_val} (resto {r})" if r > 0 else f"{q_val} (exata)"

            gabarito.append({"id": id_q, "op": f"{n1} {sinais[op]} {n2}", "res": res})
            i += 1

        html = criar_layout_html(exercicios, nomes_ops[op], nivel_label, gabarito)
        nome_arquivo = f"exercicios_{nomes_arq[op]}_{nivel_slug}_{timestamp}.html"

    caminho = os.path.join(pasta, nome_arquivo)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html)

    print("\n" + "=" * 54)
    print(f"  ✅ Arquivo criado com sucesso!")
    print(f"  📄 {caminho}")
    print()
    print("  Como imprimir / salvar como PDF:")
    print("  1. Abra o arquivo no navegador")
    print("  2. Pressione Ctrl + P")
    print("  3. Escolha a impressora ou 'Salvar como PDF'")
    print("=" * 54 + "\n")


if __name__ == "__main__":
    main()
