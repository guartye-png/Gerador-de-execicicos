import random
import os
import math
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from datetime import datetime


# ─────────────────────────────────────────────
#  FUNÇÕES AUXILIARES (MMC, MDC, FRAÇÕES, ETC.)
# ─────────────────────────────────────────────
def calcular_mmc(nums):
    atual = 1
    for n in nums:
        atual = math.lcm(atual, n)
    return atual


def calcular_mdc(nums):
    atual = nums[0]
    for n in nums[1:]:
        atual = math.gcd(atual, n)
    return atual


def fmt_br(valor):
    """Formata número decimal no padrão brasileiro (vírgula)."""
    s = f"{valor:f}".rstrip("0").rstrip(".") if "." in f"{valor:f}" else str(valor)
    if not s or s == "-0":
        s = "0"
    return s.replace(".", ",")


def gerar_mmc_mdc(nivel):
    if nivel == 1:
        a, b = random.sample(range(4, 19), 2)
        return [a, b]
    elif nivel == 2:
        a, b = random.sample(range(12, 46), 2)
        return [a, b]
    else:
        return random.sample(range(12, 61), 3)


def gerar_fracao_exercicio(nivel):
    if nivel == 1:
        op_sym = random.choice(["+", "-"])
        den = random.choice([2, 3, 4, 5, 6, 8, 10])
        n1 = random.randint(1, den + 2)
        n2 = random.randint(1, den + 2)
        f1, f2 = Fraction(n1, den), Fraction(n2, den)
        if op_sym == "-" and f1 < f2:
            f1, f2 = f2, f1
    elif nivel == 2:
        op_sym = random.choice(["+", "-", "×"])
        d1 = random.choice([2, 3, 4, 5, 6, 8, 10, 12])
        d2 = random.choice([2, 3, 4, 5, 6, 8, 10, 12])
        n1 = random.randint(1, d1 + 3)
        n2 = random.randint(1, d2 + 3)
        f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
        if op_sym == "-" and f1 < f2:
            f1, f2 = f2, f1
    else:
        op_sym = random.choice(["+", "-", "×", "÷"])
        d1 = random.choice([3, 4, 5, 6, 7, 8, 9, 10, 12, 15])
        d2 = random.choice([3, 4, 5, 6, 7, 8, 9, 10, 12, 15])
        n1 = random.randint(2, d1 + 5)
        n2 = random.randint(2, d2 + 5)
        f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
        if op_sym == "-" and f1 < f2:
            f1, f2 = f2, f1

    if op_sym == "+":
        res = f1 + f2
    elif op_sym == "-":
        res = f1 - f2
    elif op_sym == "×":
        res = f1 * f2
    else:
        res = f1 / f2

    if res.denominator == 1:
        res_str = str(res.numerator)
    elif abs(res.numerator) > res.denominator:
        inteiro = int(res.numerator / res.denominator)
        resto_num = abs(res.numerator) % res.denominator
        sinal = "-" if res < 0 else ""
        res_str = f"{sinal}{abs(inteiro)} {resto_num}/{res.denominator} (ou {res.numerator}/{res.denominator})"
    else:
        res_str = f"{res.numerator}/{res.denominator}"

    return {"f1": f1, "f2": f2, "op_sym": op_sym, "res_str": res_str}


def html_fracao(frac):
    return (
        f'<span class="frac">'
        f'<span class="frac-top">{frac.numerator}</span>'
        f'<span class="frac-bot">{frac.denominator}</span>'
        f'</span>'
    )


def gerar_potencia_raiz(nivel):
    tipo = random.choice(["pot", "raiz"])
    if tipo == "pot":
        if nivel == 1:
            base = random.randint(2, 10)
            exp = random.choice([2, 3])
        elif nivel == 2:
            base = random.randint(2, 12)
            exp = random.choice([2, 3, 4])
        else:
            base = random.choice([2, 3, 4, 5, 6, 10, 11, 12, 15])
            exp = random.choice([2, 3, 4, 5]) if base <= 5 else random.choice([2, 3])
        res = base ** exp
        return {
            "tipo": "pot",
            "base": base,
            "exp": exp,
            "op_txt": f"{base}^{exp}",
            "res": str(res),
        }
    else:
        if nivel == 1:
            indice = 2
            raiz = random.randint(2, 10)
        elif nivel == 2:
            indice = random.choice([2, 3])
            raiz = random.randint(2, 15) if indice == 2 else random.randint(2, 6)
        else:
            indice = random.choice([2, 3])
            raiz = random.randint(11, 25) if indice == 2 else random.randint(4, 10)
        radicando = raiz ** indice
        simb = "√" if indice == 2 else "∛"
        return {
            "tipo": "raiz",
            "indice": indice,
            "radicando": radicando,
            "op_txt": f"{simb}{radicando}",
            "res": str(raiz),
        }


def gerar_decimal(nivel):
    if nivel == 1:
        op_sym = random.choice(["+", "-"])
        d1 = Decimal(random.randint(10, 999)) / Decimal(10)
        d2 = Decimal(random.randint(10, 999)) / Decimal(10)
        if op_sym == "-" and d1 < d2:
            d1, d2 = d2, d1
        res = d1 + d2 if op_sym == "+" else d1 - d2
    elif nivel == 2:
        op_sym = random.choice(["+", "-", "×"])
        if op_sym in ("+", "-"):
            d1 = Decimal(random.randint(100, 9999)) / Decimal(100)
            d2 = Decimal(random.randint(100, 9999)) / Decimal(100)
            if op_sym == "-" and d1 < d2:
                d1, d2 = d2, d1
            res = d1 + d2 if op_sym == "+" else d1 - d2
        else:
            d1 = Decimal(random.randint(12, 99)) / Decimal(10)
            d2 = Decimal(random.randint(2, 9))
            res = d1 * d2
    else:
        op_sym = random.choice(["+", "-", "×", "÷"])
        if op_sym in ("+", "-"):
            d1 = Decimal(random.randint(1000, 99999)) / Decimal(100)
            d2 = Decimal(random.randint(100, 9999)) / Decimal(10)
            if op_sym == "-" and d1 < d2:
                d1, d2 = d2, d1
            res = d1 + d2 if op_sym == "+" else d1 - d2
        elif op_sym == "×":
            d1 = Decimal(random.randint(15, 250)) / Decimal(10)
            d2 = Decimal(random.randint(12, 45)) / Decimal(10)
            res = d1 * d2
        else:
            divisor = Decimal(random.choice([2, 4, 5, 8]))
            quociente = Decimal(random.randint(15, 185)) / Decimal(10)
            d1 = divisor * quociente
            d2 = divisor
            res = quociente

    s1, s2 = fmt_br(d1), fmt_br(d2)
    return {
        "n1": s1,
        "n2": s2,
        "op_sym": op_sym,
        "op_txt": f"{s1} {op_sym} {s2}",
        "res": fmt_br(res),
    }


def gerar_porcentagem(nivel):
    if nivel == 1:
        pct = random.choice([10, 20, 25, 50, 75])
        base = random.choice([40, 60, 80, 100, 120, 200, 300, 400, 500, 800, 1000])
        res = Decimal(pct * base) / Decimal(100)
        enunciado = f"{pct}% de {base}"
        return {"enunciado": enunciado, "op_txt": enunciado, "res": fmt_br(res)}
    elif nivel == 2:
        pct = random.choice([5, 12, 15, 18, 30, 35, 40, 60, 85])
        base = random.choice([50, 80, 120, 150, 200, 240, 250, 300, 450, 600])
        res = Decimal(pct * base) / Decimal(100)
        enunciado = f"{pct}% de {base}"
        return {"enunciado": enunciado, "op_txt": enunciado, "res": fmt_br(res)}
    else:
        modo = random.choice(["calc", "desc", "acre"])
        pct = random.choice([8, 12, 15, 18, 22, 25, 35, 45])
        base = random.choice([120, 150, 200, 250, 320, 400, 480, 500, 750])
        parte = Decimal(pct * base) / Decimal(100)
        if modo == "calc":
            enunciado = f"{pct}% de {base}"
            res = fmt_br(parte)
        elif modo == "desc":
            enunciado = f"R$ {base},00 com {pct}% de desconto"
            res = f"R$ {fmt_br(Decimal(base) - parte)}"
        else:
            enunciado = f"R$ {base},00 com {pct}% de acréscimo"
            res = f"R$ {fmt_br(Decimal(base) + parte)}"
        return {"enunciado": enunciado, "op_txt": enunciado, "res": res}


def gerar_regra_de_tres(nivel):
    cenarios = [
        ("cadernos", "custam R$", "quanto custam", "R$ "),
        ("operários", "produzem peças", "quantas peças produzem", " peças"),
        ("litros de tinta", "pintam m²", "quantos m² pintam", " m²"),
        ("horas", "percorrem km", "quantos km percorrem", " km"),
        ("pacotes", "contêm biscoitos", "quantos biscoitos contêm", " biscoitos"),
        ("máquinas", "fabricam garrafas", "quantas garrafas fabricam", " garrafas"),
    ]
    item, acao, pergunta, sufixo = random.choice(cenarios)

    if nivel == 1:
        a = random.randint(2, 6)
        unit = random.randint(4, 15)
        b = a * unit
        c = random.randint(3, 12)
        while c == a:
            c = random.randint(3, 12)
        x = c * unit
    elif nivel == 2:
        a = random.randint(3, 9)
        unit = random.randint(6, 25)
        b = a * unit
        c = random.randint(5, 18)
        while c == a:
            c = random.randint(5, 18)
        x = c * unit
    else:
        # Proporção não unitária inteira: (b * c) múltiplo de a
        fator_base = random.randint(2, 6)
        a = fator_base * random.randint(2, 4)
        b = fator_base * random.randint(5, 18)
        mult_c = a // fator_base
        c = mult_c * random.randint(3, 9)
        while c == a:
            c = mult_c * random.randint(3, 9)
        x = (b * c) // a

    if "R$" in acao:
        texto = f"Se {a} {item} custam R$ {b},00, {pergunta} {c} {item}?"
        res_txt = f"R$ {x},00"
    else:
        verbo, obj = acao.split(" ", 1)
        texto = f"Se {a} {item} {verbo} {b} {obj}, {pergunta} {c} {item}?"
        res_txt = f"{x}{sufixo}"

    return {"texto": texto, "op_txt": f"{a} → {b} | {c} → x", "res": res_txt}


def gerar_expressao(nivel):
    if nivel == 1:
        # Sem parênteses, 3 termos respeitando prioridade
        a = random.randint(5, 30)
        b = random.randint(2, 9)
        c = random.randint(2, 9)
        if random.choice([True, False]):
            expr_disp = f"{a} + {b} × {c}"
            val = a + b * c
        else:
            base = b * c
            a = random.randint(base + 2, base + 35)
            expr_disp = f"{a} − {b} × {c}"
            val = a - b * c
    elif nivel == 2:
        # Com parênteses
        a = random.randint(4, 20)
        b = random.randint(3, 15)
        c = random.randint(2, 8)
        d = random.randint(2, 12)
        if random.choice([True, False]):
            expr_disp = f"({a} + {b}) × {c} − {d}"
            val = (a + b) * c - d
        else:
            q = random.randint(3, 12)
            soma = q * c
            a = random.randint(1, soma - 1)
            b = soma - a
            expr_disp = f"({a} + {b}) ÷ {c} + {d}"
            val = (a + b) // c + d
    else:
        # Com colchetes e parênteses
        a = random.randint(2, 6)
        b = random.randint(3, 10)
        c = random.randint(2, 5)
        d = random.randint(2, 9)
        e = random.randint(5, 25)
        expr_disp = f"{e} + [{a} × ({b} + {c}) − {d}]"
        val = e + (a * (b + c) - d)

    return {"expr": expr_disp, "op_txt": expr_disp, "res": str(val)}


def gerar_equacao(nivel):
    if nivel == 1:
        x = random.randint(2, 15)
        a = random.randint(2, 9)
        if random.choice([True, False]):
            b = random.randint(1, 25)
            c = a * x + b
            eq = f"{a}x + {b} = {c}"
        else:
            b = random.randint(1, a * x - 1)
            c = a * x - b
            eq = f"{a}x − {b} = {c}"
    elif nivel == 2:
        x = random.randint(2, 16)
        a = random.randint(4, 12)
        c = random.randint(1, a - 2)
        b = random.randint(2, 20)
        d = (a - c) * x + b
        eq = f"{a}x + {b} = {c}x + {d}"
    else:
        x = random.randint(2, 14)
        a = random.randint(2, 6)
        b = random.randint(1, 8)
        c = random.randint(2, 5)
        d = random.randint(1, 15)
        # a(x + b) = cx + rhs  => rhs = a*x + a*b - c*x
        rhs = a * (x + b) - c * x
        if rhs >= 0:
            eq = f"{a}(x + {b}) = {c}x + {rhs}"
        else:
            eq = f"{a}(x + {b}) + {abs(rhs)} = {c}x"

    return {"eq": eq, "op_txt": eq, "res": f"x = {x}"}


def gerar_medidas(nivel):
    # Lista de (origem, destino, fator_mult_ou_div, operacao)
    conv_f = [
        ("km", "m", 1000, "mul"),
        ("m", "cm", 100, "mul"),
        ("cm", "mm", 10, "mul"),
        ("kg", "g", 1000, "mul"),
        ("L", "mL", 1000, "mul"),
        ("h", "min", 60, "mul"),
    ]
    conv_m = conv_f + [
        ("m", "km", 1000, "div"),
        ("cm", "m", 100, "div"),
        ("g", "kg", 1000, "div"),
        ("mL", "L", 1000, "div"),
        ("min", "s", 60, "mul"),
    ]
    conv_d = conv_m + [
        ("km", "cm", 100000, "mul"),
        ("t", "kg", 1000, "mul"),
        ("h", "s", 3600, "mul"),
        ("mm", "m", 1000, "div"),
    ]

    pool = conv_f if nivel == 1 else (conv_m if nivel == 2 else conv_d)
    u_orig, u_dest, fator, modo = random.choice(pool)

    if modo == "mul":
        if nivel == 1:
            val = Decimal(random.randint(2, 25))
        elif nivel == 2:
            val = Decimal(random.randint(15, 180)) / Decimal(10)
        else:
            val = Decimal(random.randint(125, 4500)) / Decimal(100)
        res = val * Decimal(fator)
    else:
        if nivel == 2:
            base = random.randint(2, 85) * (fator // 10)
            val = Decimal(base)
        else:
            base = random.randint(15, 950) * (fator // 100)
            val = Decimal(base)
        res = val / Decimal(fator)

    enunc = f"Converta {fmt_br(val)} {u_orig} para {u_dest}"
    return {
        "enunciado": enunc,
        "op_txt": f"{fmt_br(val)} {u_orig} → {u_dest}",
        "res": f"{fmt_br(res)} {u_dest}",
    }


def gerar_geometria(nivel):
    figura = random.choice(["quadrado", "retangulo", "triangulo"])
    pedido = random.choice(["Perímetro", "Área"])

    if figura == "quadrado":
        lado = random.randint(3, 12) if nivel == 1 else (random.randint(8, 25) if nivel == 2 else random.randint(15, 45))
        enunc = f"{pedido} de um quadrado de lado {lado} cm"
        val = 4 * lado if pedido == "Perímetro" else lado * lado
        un = "cm" if pedido == "Perímetro" else "cm²"
    elif figura == "retangulo":
        b = random.randint(4, 14) if nivel == 1 else (random.randint(10, 28) if nivel == 2 else random.randint(18, 50))
        h = random.randint(2, b - 1)
        enunc = f"{pedido} de um retângulo de base {b} cm e altura {h} cm"
        val = 2 * (b + h) if pedido == "Perímetro" else b * h
        un = "cm" if pedido == "Perímetro" else "cm²"
    else:
        if pedido == "Perímetro":
            l1 = random.randint(4, 15) if nivel == 1 else random.randint(10, 35)
            l2 = random.randint(4, 15) if nivel == 1 else random.randint(10, 35)
            l3 = random.randint(abs(l1 - l2) + 1, l1 + l2 - 1)
            enunc = f"Perímetro de um triângulo de lados {l1} cm, {l2} cm e {l3} cm"
            val = l1 + l2 + l3
            un = "cm"
        else:
            b = random.randint(4, 16) if nivel == 1 else random.randint(10, 40)
            h = random.randint(2, 14) if nivel == 1 else random.randint(8, 30)
            if (b * h) % 2 != 0:
                b += 1
            enunc = f"Área de um triângulo de base {b} cm e altura {h} cm"
            val = (b * h) // 2
            un = "cm²"

    return {"enunciado": enunc, "op_txt": enunc, "res": f"{val} {un}"}


# ─────────────────────────────────────────────
#  GERAÇÃO DE NÚMEROS (OPERAÇÕES 1 A 4)
# ─────────────────────────────────────────────
def gerar_numeros(op, nivel):
    if op == 1:  # Adição
        if nivel == 1:
            return [random.randint(100, 999), random.randint(100, 999)]
        if nivel == 2:
            return [random.randint(1000, 9999), random.randint(100, 999)]
        return [random.randint(1000, 9999), random.randint(1000, 9999)]

    elif op == 2:  # Subtração
        if nivel == 1:
            n1 = random.randint(100, 999)
            return [n1, random.randint(10, n1)]
        elif nivel == 2:
            n1 = random.randint(1000, 9999)
            return [n1, random.randint(100, n1)]
        else:
            n1 = random.choice([3030, 4020, 5050, 6040, 7030, 8020, 9050])
            return [n1, random.randint(1000, n1 - 1)]

    elif op == 3:  # Multiplicação
        if nivel == 1:
            return [random.randint(10, 99), random.randint(2, 9)]
        if nivel == 2:
            return [random.randint(100, 999), random.randint(2, 9)]
        return [random.randint(100, 299), random.randint(11, 39)]

    elif op == 4:  # Divisão
        if nivel == 1:
            d = random.randint(3, 9)
            q = random.randint(12, 85)
        elif nivel == 2:
            d = random.randint(11, 19)
            q = random.randint(15, 60)
        else:
            d = random.randint(21, 49)
            q = random.randint(20, 99)
        return [(d * q) + random.randint(0, d - 1), d]


# ─────────────────────────────────────────────
#  BLOCO HTML DO CABEÇALHO DO ALUNO + GABARITO
# ─────────────────────────────────────────────
def html_cabecalho_aluno(incluir_cabecalho):
    if not incluir_cabecalho:
        return ""
    return """
    <div class="aluno-card">
        <div class="aluno-row">
            <div class="aluno-field" style="flex: 3;">
                <span class="aluno-label">Nome:</span>
                <span class="aluno-line"></span>
            </div>
            <div class="aluno-field" style="flex: 1;">
                <span class="aluno-label">Turma:</span>
                <span class="aluno-line"></span>
            </div>
            <div class="aluno-field" style="flex: 1.2;">
                <span class="aluno-label">Data:</span>
                <span class="aluno-line">____/____/______</span>
            </div>
        </div>
    </div>
"""


CSS_ALUNO = """
        .aluno-card {
            background: #fff;
            border: 2px solid #cbd5e1;
            border-radius: 12px;
            padding: 14px 20px;
            margin-bottom: 24px;
        }
        .aluno-row {
            display: flex;
            gap: 20px;
            align-items: flex-end;
        }
        .aluno-field {
            display: flex;
            align-items: flex-end;
            gap: 8px;
        }
        .aluno-label {
            font-size: 10.5pt;
            font-weight: 800;
            color: #334155;
            white-space: nowrap;
        }
        .aluno-line {
            flex: 1;
            border-bottom: 2px solid #94a3b8;
            font-size: 10pt;
            color: #64748b;
            text-align: center;
            min-height: 18px;
        }
"""


# ─────────────────────────────────────────────
#  HTML — FOLHA EM GRADE (OPERAÇÕES E TÓPICOS)
# ─────────────────────────────────────────────
def criar_layout_html(exercicios, operacao, nivel, gabarito, incluir_cabecalho=True, modo_gabarito="mesmo"):
    cor_op = {
        "Adição":                   ("#2563eb", "#dbeafe", "➕"),
        "Subtração":                ("#dc2626", "#fee2e2", "➖"),
        "Multiplicação":            ("#7c3aed", "#ede9fe", "✖"),
        "Divisão":                  ("#059669", "#d1fae5", "➗"),
        "MMC":                      ("#d97706", "#fef3c7", "🔢"),
        "MDC":                      ("#0891b2", "#cffafe", "🧮"),
        "Frações":                  ("#be185d", "#fce7f3", "🍕"),
        "Potenciação e Radiciação": ("#4f46e5", "#e0e7ff", "⚡"),
        "Números Decimais":         ("#0d9488", "#ccfbf1", "💠"),
        "Porcentagem":              ("#ea580c", "#ffedd5", "💯"),
        "Regra de Três":            ("#9333ea", "#f3e8ff", "⚖️"),
        "Expressões Numéricas":     ("#b91c1c", "#fee2e2", "🧠"),
        "Equações do 1º Grau":      ("#1d4ed8", "#dbeafe", "🔍"),
        "Medidas e Conversões":     ("#15803d", "#dcfce7", "📏"),
        "Geometria Básica":         ("#a16207", "#fef9c3", "📐"),
    }
    cor, cor_leve, icone = cor_op.get(operacao, ("#1e3a8a", "#e0e7ff", "🔢"))

    # Grade de 2 colunas para questões com enunciado mais longo
    cols = 2 if operacao in ("Regra de Três", "Expressões Numéricas", "Medidas e Conversões", "Geometria Básica") else 3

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
            background: {cor}; color: #fff; border-radius: 16px; padding: 20px 28px; margin-bottom: 20px;
        }}
        .header-left {{ display: flex; align-items: center; gap: 14px; }}
        .header-icon {{ font-size: 36px; background: rgba(255,255,255,.18); border-radius: 12px;
                        width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; }}
        .header-title {{ font-size: 21pt; font-weight: 900; letter-spacing: -0.5px; }}
        .header-sub   {{ font-size: 11pt; opacity: .82; font-weight: 600; margin-top: 2px; }}
        .badge-nivel  {{ background: rgba(255,255,255,.22); border: 2px solid rgba(255,255,255,.45);
                         border-radius: 999px; padding: 6px 18px; font-size: 11pt; font-weight: 800; }}
{CSS_ALUNO}
        .grid {{ display: grid; grid-template-columns: repeat({cols}, 1fr); gap: 20px; margin-bottom: 32px; }}

        .box {{
            background: #fff; border: 2px solid {cor_leve}; border-radius: 14px;
            padding: 18px 16px 24px; min-height: 205px; page-break-inside: avoid;
            display: flex; flex-direction: column; align-items: center; justify-content: flex-start;
        }}
        .q-num {{ align-self: flex-start; background: {cor_leve}; color: {cor};
                  font-size: 9pt; font-weight: 800; border-radius: 999px;
                  padding: 2px 10px; margin-bottom: 14px; letter-spacing: .5px; }}

        /* Conta vertical */
        .math-block {{ font-family: 'Courier New', monospace; font-size: 24pt; font-weight: 700;
                       text-align: right; width: 155px; color: #0f172a; line-height: 1.5; }}
        .math-op    {{ color: {cor}; }}
        .math-line  {{ border-top: 3px solid #0f172a; margin-top: 6px; padding-top: 6px; }}
        .math-blank {{ color: transparent; user-select: none; }}

        /* Divisão */
        .div-wrap {{
            margin-top: 16px; display: inline-flex; align-items: stretch;
            font-family: 'Courier New', monospace; font-size: 30pt; font-weight: 700; color: #0f172a; line-height: 1.3;
        }}
        .div-dividendo {{ padding: 6px 14px 6px 6px; border-right: 4px solid #0f172a; white-space: nowrap; }}
        .div-right {{ display: flex; flex-direction: column; }}
        .div-divisor {{ padding: 6px 18px 6px 14px; border-bottom: 4px solid #0f172a; white-space: nowrap; min-width: 80px; }}
        .div-quociente {{ padding: 8px 18px 6px 14px; min-height: 48px; color: transparent; user-select: none; }}

        /* MMC e MDC */
        .mmc-mdc-box {{ margin-top: 12px; text-align: center; font-family: 'Courier New', monospace; font-size: 20pt; font-weight: 800; color: #0f172a; }}
        .mmc-mdc-label {{ font-family: 'Nunito', sans-serif; font-size: 11pt; font-weight: 800; color: {cor}; text-transform: uppercase; margin-bottom: 6px; }}

        /* Frações */
        .frac-box {{ margin-top: 14px; display: flex; flex-direction: column; align-items: center; gap: 18px; }}
        .frac-expr {{ display: inline-flex; align-items: center; gap: 10px; font-family: 'Courier New', monospace; font-size: 20pt; font-weight: 800; color: #0f172a; }}
        .frac {{ display: inline-flex; flex-direction: column; align-items: center; line-height: 1.15; vertical-align: middle; }}
        .frac-top {{ padding: 0 6px 2px; border-bottom: 2.5px solid #0f172a; }}
        .frac-bot {{ padding: 2px 6px 0; }}
        .frac-op {{ color: {cor}; font-size: 22pt; }}

        /* Potência e Raiz */
        .pot-expr {{ margin-top: 14px; font-family: 'Courier New', monospace; font-size: 26pt; font-weight: 800; color: #0f172a; }}
        .pot-expr sup {{ font-size: 15pt; color: {cor}; }}

        /* Expressões e Equações */
        .expr-text {{
            margin-top: 14px; font-family: 'Courier New', monospace; font-size: 17pt;
            font-weight: 800; color: #0f172a; text-align: center; line-height: 1.4;
        }}

        /* Problemas / Enunciados (Porcentagem, Regra de 3, Medidas, Geometria) */
        .prob-text {{
            margin-top: 4px; font-size: 12.5pt; font-weight: 700; color: #0f172a;
            text-align: center; line-height: 1.45; padding: 0 6px;
        }}

        .ans-line {{
            margin-top: auto; padding-top: 22px; border-bottom: 2px dashed #94a3b8;
            width: 150px; height: 30px;
        }}
        .ans-line-wide {{
            margin-top: auto; padding-top: 26px; border-bottom: 2px dashed #94a3b8;
            width: 85%; height: 36px;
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
{html_cabecalho_aluno(incluir_cabecalho)}
    <div class="grid">
"""
    for q in exercicios:
        html += f'    <div class="box">\n        <div class="q-num">{q["id"]}</div>\n'

        if operacao in ("MMC", "MDC"):
            nums_str = " ; ".join(str(x) for x in q["nums"])
            html += f'''        <div class="mmc-mdc-box">
            <div class="mmc-mdc-label">{operacao} de</div>
            <div>({nums_str})</div>
        </div>
        <div class="ans-line"></div>\n'''

        elif operacao == "Frações":
            html += f'''        <div class="frac-box">
            <div class="frac-expr">
                {html_fracao(q["f1"])}
                <span class="frac-op">{q["op_sym"]}</span>
                {html_fracao(q["f2"])}
                <span>=</span>
            </div>
        </div>
        <div class="ans-line"></div>\n'''

        elif operacao == "Potenciação e Radiciação":
            if q["tipo"] == "pot":
                expr_html = f'{q["base"]}<sup>{q["exp"]}</sup> ='
            else:
                simb = "√" if q["indice"] == 2 else "∛"
                expr_html = f'{simb}{q["radicando"]} ='
            html += f'''        <div class="pot-expr">{expr_html}</div>
        <div class="ans-line"></div>\n'''

        elif operacao == "Números Decimais":
            if q["op_sym"] in ("+", "-"):
                blank = "&nbsp;" * (max(len(q["n1"]), len(q["n2"])) + 2)
                html += f'''        <div class="math-block">
            &nbsp;&nbsp;{q["n1"]}<br>
            <span class="math-op">{q["op_sym"]}</span>&nbsp;{q["n2"]}
            <div class="math-line"><span class="math-blank">{blank}</span></div>
        </div>\n'''
            else:
                html += f'''        <div class="expr-text">{q["n1"]} <span class="math-op">{q["op_sym"]}</span> {q["n2"]} =</div>
        <div class="ans-line"></div>\n'''

        elif operacao == "Expressões Numéricas":
            html += f'''        <div class="expr-text">{q["expr"]} =</div>
        <div class="ans-line-wide"></div>\n'''

        elif operacao == "Equações do 1º Grau":
            html += f'''        <div class="expr-text">{q["eq"]}</div>
        <div class="ans-line"></div>\n'''

        elif operacao in ("Porcentagem", "Regra de Três", "Medidas e Conversões", "Geometria Básica"):
            classe_linha = "ans-line-wide" if cols == 2 else "ans-line"
            html += f'''        <div class="prob-text">{q["enunciado"]}</div>
        <div class="{classe_linha}"></div>\n'''

        elif operacao != "Divisão":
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

    html += "\n    </div>\n"

    if modo_gabarito == "mesmo":
        html += f"""    <div class="page-break"></div>
    <div class="gab-header">
        <div class="gab-icon">✅</div>
        <div><div class="gab-title">Gabarito</div>
        <div class="gab-sub">{operacao} · {nivel} · {len(gabarito)} questões</div></div>
    </div>
    <table class="gabarito">
        <thead><tr>
            <th style="width:12%">Questão</th>
            <th style="width:52%">Exercício</th>
            <th style="width:36%">Resposta</th>
        </tr></thead>
        <tbody>
"""
        for g in gabarito:
            html += f'        <tr><td><span class="q-badge">{g["id"]}</span></td><td>{g["op"]}</td><td><span class="res-val">{g["res"]}</span></td></tr>\n'
        html += "        </tbody>\n    </table>\n"

    html += f'    <div class="footer">Gerado automaticamente · Atividade de Matemática · {operacao} ({nivel})</div>\n</body></html>'
    return html


# ─────────────────────────────────────────────
#  HTML — FOLHA HORIZONTAL (CONTAS MISTAS EXPANDIDAS)
# ─────────────────────────────────────────────
def criar_layout_horizontal(exercicios_mix, titulo_folha, subtitulo_folha, nivel_label, gabarito_mix, incluir_cabecalho=True, modo_gabarito="mesmo"):
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>{titulo_folha}</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ font-family: 'Nunito', Arial, sans-serif; background: #f8fafc; color: #1e293b; padding: 32px 40px; }}

        .header {{
            display: flex; align-items: center; justify-content: space-between;
            background: linear-gradient(135deg,#1e40af,#7c3aed);
            color: #fff; border-radius: 16px; padding: 20px 28px; margin-bottom: 20px;
        }}
        .header-left {{ display: flex; align-items: center; gap: 14px; }}
        .header-icon {{ font-size: 36px; background: rgba(255,255,255,.18); border-radius: 12px;
                        width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; }}
        .header-title {{ font-size: 21pt; font-weight: 900; }}
        .header-sub   {{ font-size: 11pt; opacity: .82; font-weight: 600; margin-top: 2px; }}
        .badge-nivel  {{ background: rgba(255,255,255,.22); border: 2px solid rgba(255,255,255,.45);
                         border-radius: 999px; padding: 6px 18px; font-size: 11pt; font-weight: 800; }}
{CSS_ALUNO}
        .instrucao {{
            background: #eff6ff; border-left: 5px solid #2563eb; border-radius: 8px;
            padding: 12px 18px; margin-bottom: 24px; font-size: 11pt; color: #1e40af; font-weight: 700;
        }}

        .grid-h {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 16px 28px;
            margin-bottom: 32px;
        }}

        .conta-linha {{
            display: flex;
            align-items: center;
            gap: 8px;
            page-break-inside: avoid;
            padding: 12px 0 10px;
            border-bottom: 2px dashed #e2e8f0;
        }}
        .q-num-h {{
            background: #f1f5f9; color: #64748b;
            font-size: 8.5pt; font-weight: 800; border-radius: 6px;
            padding: 3px 8px; white-space: nowrap; letter-spacing: .3px;
        }}
        .conta-expr {{
            font-family: 'Courier New', monospace;
            font-size: 16.5pt;
            font-weight: 700;
            color: #0f172a;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            flex-wrap: wrap;
        }}
        .frac {{ display: inline-flex; flex-direction: column; align-items: center; line-height: 1.1; font-size: 13pt; }}
        .frac-top {{ padding: 0 4px 1px; border-bottom: 2px solid #0f172a; }}
        .frac-bot {{ padding: 1px 4px 0; }}
        .sinal-add {{ color: #2563eb; }}
        .sinal-sub {{ color: #dc2626; }}
        .sinal-mul {{ color: #7c3aed; }}
        .sinal-div {{ color: #059669; }}
        .sinal-ext {{ color: #be185d; }}
        .igual     {{ color: #64748b; margin: 0 2px; }}
        .linha-res {{
            display: inline-block;
            width: 85px;
            border-bottom: 3px solid #0f172a;
            vertical-align: bottom;
            margin-bottom: 2px;
        }}

        .page-break {{ page-break-before: always; }}
        .gab-header {{ display: flex; align-items: center; gap: 12px; background: #0f172a; color: #fff;
                       border-radius: 16px; padding: 16px 24px; margin-bottom: 22px; }}
        .gab-icon  {{ font-size: 26px; }}
        .gab-title {{ font-size: 18pt; font-weight: 900; }}
        .gab-sub   {{ font-size: 10pt; opacity: .65; font-weight: 600; }}

        .grid-gab {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px 20px;
        }}
        .gab-item {{
            background: #fff; border: 1px solid #e2e8f0; border-radius: 10px;
            padding: 10px 14px; display: flex; align-items: center; gap: 10px;
        }}
        .gab-badge {{ font-size: 8pt; font-weight: 800; color: #64748b;
                      background: #f1f5f9; border-radius: 5px; padding: 2px 6px; white-space: nowrap; }}
        .gab-expr  {{ font-family: 'Courier New', monospace; font-size: 11pt; color: #374151; }}
        .gab-res   {{ font-family: 'Courier New', monospace; font-size: 11.5pt; font-weight: 800; color: #059669; margin-left: auto; }}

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
                <div class="header-title">{titulo_folha}</div>
                <div class="header-sub">{subtitulo_folha}</div>
            </div>
        </div>
        <div class="badge-nivel">{nivel_label}</div>
    </div>
{html_cabecalho_aluno(incluir_cabecalho)}
    <div class="instrucao">
        ✏️ Copie cada exercício no caderno e resolva!
    </div>

    <div class="grid-h">
"""
    for q in exercicios_mix:
        html += f'''    <div class="conta-linha">
        <span class="q-num-h">{q["id"]}</span>
        <span class="conta-expr">{q["expr_html"]}</span>
    </div>\n'''

    html += "\n    </div>\n"

    if modo_gabarito == "mesmo":
        html += f"""    <div class="page-break"></div>
    <div class="gab-header">
        <div class="gab-icon">✅</div>
        <div><div class="gab-title">Gabarito</div>
        <div class="gab-sub">{titulo_folha} · {nivel_label} · {len(gabarito_mix)} questões</div></div>
    </div>
    <div class="grid-gab">
"""
        for g in gabarito_mix:
            html += f'    <div class="gab-item"><span class="gab-badge">{g["id"]}</span><span class="gab-expr">{g["op"]}</span><span class="gab-res">{g["res"]}</span></div>\n'
        html += "    </div>\n"

    html += f'    <div class="footer">Gerado automaticamente · Atividade de Matemática · {titulo_folha} ({nivel_label})</div>\n</body></html>'
    return html


# ─────────────────────────────────────────────
#  HTML — GABARITO EM ARQUIVO SEPARADO
# ─────────────────────────────────────────────
def criar_html_gabarito_separado(titulo_atividade, nivel, gabarito):
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Gabarito — {titulo_atividade}</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ font-family: 'Nunito', Arial, sans-serif; background: #f8fafc; color: #1e293b; padding: 32px 40px; }}
        .gab-header {{ display: flex; align-items: center; justify-content: space-between;
                       background: #0f172a; color: #fff; border-radius: 16px; padding: 20px 28px; margin-bottom: 24px; }}
        .gab-left {{ display: flex; align-items: center; gap: 14px; }}
        .gab-icon  {{ font-size: 32px; }}
        .gab-title {{ font-size: 20pt; font-weight: 900; }}
        .gab-sub   {{ font-size: 11pt; opacity: .72; font-weight: 600; }}
        .badge-nivel {{ background: rgba(255,255,255,.18); border: 2px solid rgba(255,255,255,.35);
                        border-radius: 999px; padding: 6px 18px; font-size: 11pt; font-weight: 800; }}
        table.gabarito {{ width: 100%; border-collapse: collapse; background: #fff;
                          border-radius: 12px; overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,.06); }}
        table.gabarito th {{ background: #1e293b; color: #e2e8f0; padding: 12px 16px;
                             text-align: left; font-size: 10pt; font-weight: 700; text-transform: uppercase; }}
        table.gabarito td {{ padding: 11px 16px; border-bottom: 1px solid #f1f5f9; font-size: 11pt; }}
        table.gabarito tr:nth-child(even) td {{ background: #f8fafc; }}
        .q-badge {{ background: #e0e7ff; color: #1e3a8a; font-weight: 800; border-radius: 6px; padding: 2px 8px; font-size: 10pt; }}
        .res-val {{ font-weight: 800; color: #059669; font-size: 12pt; }}
        .footer {{ text-align: center; font-size: 9pt; color: #94a3b8; margin-top: 28px;
                   padding-top: 12px; border-top: 1px solid #e2e8f0; }}
        @media print {{ body {{ background: #fff; padding: 20px; }} }}
    </style>
</head>
<body>
    <div class="gab-header">
        <div class="gab-left">
            <div class="gab-icon">✅</div>
            <div>
                <div class="gab-title">Gabarito Oficial — {titulo_atividade}</div>
                <div class="gab-sub">{len(gabarito)} questões · Folha do Professor</div>
            </div>
        </div>
        <div class="badge-nivel">{nivel}</div>
    </div>
    <table class="gabarito">
        <thead><tr>
            <th style="width:12%">Questão</th>
            <th style="width:52%">Exercício</th>
            <th style="width:36%">Resposta</th>
        </tr></thead>
        <tbody>
"""
    for g in gabarito:
        html += f'        <tr><td><span class="q-badge">{g["id"]}</span></td><td>{g["op"]}</td><td><span class="res-val">{g["res"]}</span></td></tr>\n'
    html += f"""        </tbody>
    </table>
    <div class="footer">Gabarito gerado automaticamente · {titulo_atividade} ({nivel})</div>
</body></html>"""
    return html


# ─────────────────────────────────────────────
#  GERADOR DE ITEM PARA CONTAS MISTAS EXPANDIDAS
# ─────────────────────────────────────────────
def gerar_item_misto(cat, nivel, sinais):
    if cat in (1, 2, 3, 4):
        n1, n2 = gerar_numeros(cat, nivel)
        classe_sinal = {1: "sinal-add", 2: "sinal-sub", 3: "sinal-mul", 4: "sinal-div"}[cat]
        sym = sinais[cat]
        expr_html = f'{n1}&nbsp;<span class="{classe_sinal}">{sym}</span>&nbsp;{n2}&nbsp;<span class="igual">=</span>&nbsp;<span class="linha-res">&nbsp;</span>'
        if cat == 1:
            res = str(n1 + n2)
        elif cat == 2:
            res = str(n1 - n2)
        elif cat == 3:
            res = str(n1 * n2)
        else:
            q_val, r = divmod(n1, n2)
            res = f"{q_val} (r.{r})" if r > 0 else f"{q_val}"
        return f"op_{cat}_{n1}_{n2}", expr_html, f"{n1} {sym} {n2}", res

    elif cat == "frac":
        item = gerar_fracao_exercicio(nivel)
        expr_html = (
            f'{html_fracao(item["f1"])}<span class="sinal-ext">{item["op_sym"]}</span>'
            f'{html_fracao(item["f2"])}<span class="igual">=</span><span class="linha-res">&nbsp;</span>'
        )
        op_txt = f"{item['f1'].numerator}/{item['f1'].denominator} {item['op_sym']} {item['f2'].numerator}/{item['f2'].denominator}"
        return ("frac", item["f1"], item["f2"], item["op_sym"]), expr_html, op_txt, item["res_str"]

    elif cat == "dec":
        item = gerar_decimal(nivel)
        expr_html = f'{item["n1"]}&nbsp;<span class="sinal-ext">{item["op_sym"]}</span>&nbsp;{item["n2"]}&nbsp;<span class="igual">=</span>&nbsp;<span class="linha-res">&nbsp;</span>'
        return ("dec", item["op_txt"]), expr_html, item["op_txt"], item["res"]

    elif cat == "expr":
        item = gerar_expressao(nivel)
        expr_html = f'{item["expr"]}&nbsp;<span class="igual">=</span>&nbsp;<span class="linha-res">&nbsp;</span>'
        return ("expr", item["expr"]), expr_html, item["op_txt"], item["res"]

    else:  # "pot"
        item = gerar_potencia_raiz(nivel)
        if item["tipo"] == "pot":
            expr_html = f'{item["base"]}<sup>{item["exp"]}</sup>&nbsp;<span class="igual">=</span>&nbsp;<span class="linha-res">&nbsp;</span>'
        else:
            simb = "√" if item["indice"] == 2 else "∛"
            expr_html = f'{simb}{item["radicando"]}&nbsp;<span class="igual">=</span>&nbsp;<span class="linha-res">&nbsp;</span>'
        return ("pot", item["op_txt"]), expr_html, item["op_txt"], item["res"]


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
def main():
    print("=" * 60)
    print("   📐  GERADOR DE ATIVIDADES DE MATEMÁTICA — COMPLETO")
    print("=" * 60)

    print("""
  TIPO DE ATIVIDADE:
  [1]  Adição                   (conta empilhada)
  [2]  Subtração                (conta empilhada)
  [3]  Multiplicação            (conta empilhada)
  [4]  Divisão                  (caixinha)
  [5]  Contas Mistas            (4 operações no caderno)
  [6]  MMC                      (mínimo múltiplo comum)
  [7]  MDC                      (máximo divisor comum)
  [8]  Frações                  (operações com frações)
  [9]  Potenciação e Radiciação (potências e raízes exatas)
  [10] Números Decimais         (operações com vírgula)
  [11] Porcentagem              (cálculo, desconto e acréscimo)
  [12] Regra de Três Simples    (problemas de proporção)
  [13] Expressões Numéricas     (ordem das operações e sinais)
  [14] Equações do 1º Grau      (encontre o valor de x)
  [15] Medidas e Conversões     (comprimento, massa, capacidade, tempo)
  [16] Geometria Básica         (perímetro e área)
  [17] Mistas Avançadas         (4 ops + frações + decimais + expressões + potências)
""")
    while True:
        try:
            op = int(input("  Escolha (1-17): "))
            if 1 <= op <= 17:
                break
            print("  ⚠ Escolha de 1 a 17.")
        except ValueError:
            print("  ⚠ Digite um número.")

    print("\n  [1] Fácil\n  [2] Médio\n  [3] Difícil")
    while True:
        try:
            nivel = int(input("  Nível (1-3): "))
            if nivel in [1, 2, 3]:
                break
            print("  ⚠ Escolha de 1 a 3.")
        except ValueError:
            print("  ⚠ Digite um número.")

    while True:
        try:
            qtd = int(input("\n  Quantos exercícios? (ex: 6, 9, 12, 20): "))
            if qtd > 0:
                break
            print("  ⚠ Deve ser maior que zero.")
        except ValueError:
            print("  ⚠ Digite um número inteiro.")

    resp_cab = input("\n  Incluir cabeçalho do aluno (Nome, Turma, Data)? [S/n]: ").strip().lower()
    incluir_cabecalho = resp_cab != "n"

    print("""
  OPÇÃO DE GABARITO:
  [1] Na última página do mesmo arquivo (padrão)
  [2] Em um arquivo HTML separado (só para o professor)
  [3] Não gerar gabarito
""")
    while True:
        try:
            gab_opt = int(input("  Gabarito (1-3): "))
            if gab_opt in [1, 2, 3]:
                break
            print("  ⚠ Escolha 1, 2 ou 3.")
        except ValueError:
            print("  ⚠ Digite um número.")

    modo_gabarito = {1: "mesmo", 2: "separado", 3: "nenhum"}[gab_opt]

    nomes_ops = {
        1:  "Adição",
        2:  "Subtração",
        3:  "Multiplicação",
        4:  "Divisão",
        5:  "Contas Mistas",
        6:  "MMC",
        7:  "MDC",
        8:  "Frações",
        9:  "Potenciação e Radiciação",
        10: "Números Decimais",
        11: "Porcentagem",
        12: "Regra de Três",
        13: "Expressões Numéricas",
        14: "Equações do 1º Grau",
        15: "Medidas e Conversões",
        16: "Geometria Básica",
        17: "Mistas Avançadas",
    }
    nomes_niveis = {1: "Fácil", 2: "Médio", 3: "Difícil"}
    nomes_arq = {
        1: "adicao", 2: "subtracao", 3: "multiplicacao", 4: "divisao",
        5: "mistas", 6: "mmc", 7: "mdc", 8: "fracoes",
        9: "potencia_raiz", 10: "decimais", 11: "porcentagem", 12: "regra_de_tres",
        13: "expressoes", 14: "equacoes_1grau", 15: "medidas", 16: "geometria",
        17: "mistas_avancadas",
    }
    sinais = {1: "+", 2: "−", 3: "×", 4: "÷"}

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    pasta = os.path.dirname(os.path.abspath(__file__))
    nivel_label = nomes_niveis[nivel]
    nivel_slug = nivel_label.lower().replace("á", "a").replace("é", "e").replace("í", "i")

    exercicios, gabarito, usadas = [], [], set()
    i = 1
    tentativas = 0

    while i <= qtd:
        tentativas += 1
        if tentativas > 12000:
            print("  ⚠ Não foi possível gerar combinações únicas suficientes.")
            break

        id_q = f"Q{i:02d}"

        if op in (1, 2, 3, 4):
            n1, n2 = gerar_numeros(op, nivel)
            chave = f"{n1}_{n2}"
            if chave in usadas:
                continue
            usadas.add(chave)
            exercicios.append({"id": id_q, "n1": n1, "n2": n2, "op": sinais[op]})
            if op == 1:
                res = str(n1 + n2)
            elif op == 2:
                res = str(n1 - n2)
            elif op == 3:
                res = str(n1 * n2)
            else:
                q_val, r = divmod(n1, n2)
                res = f"{q_val} (resto {r})" if r > 0 else f"{q_val} (exata)"
            gabarito.append({"id": id_q, "op": f"{n1} {sinais[op]} {n2}", "res": res})

        elif op == 5:
            cats = [1, 2, 3, 4]
            cat = cats[(i - 1) % len(cats)]
            chave, expr_html, op_txt, res = gerar_item_misto(cat, nivel, sinais)
            if chave in usadas:
                continue
            usadas.add(chave)
            exercicios.append({"id": id_q, "expr_html": expr_html})
            gabarito.append({"id": id_q, "op": op_txt, "res": res})

        elif op == 17:
            cats = [1, 2, 3, 4, "frac", "dec", "expr", "pot"]
            cat = cats[(i - 1) % len(cats)]
            chave, expr_html, op_txt, res = gerar_item_misto(cat, nivel, sinais)
            if chave in usadas:
                continue
            usadas.add(chave)
            exercicios.append({"id": id_q, "expr_html": expr_html})
            gabarito.append({"id": id_q, "op": op_txt, "res": res})

        elif op in (6, 7):
            nums = gerar_mmc_mdc(nivel)
            chave = tuple(sorted(nums))
            if chave in usadas:
                continue
            usadas.add(chave)
            exercicios.append({"id": id_q, "nums": nums})
            val = calcular_mmc(nums) if op == 6 else calcular_mdc(nums)
            nums_txt = " ; ".join(str(x) for x in nums)
            gabarito.append({"id": id_q, "op": f"{nomes_ops[op]}({nums_txt})", "res": str(val)})

        elif op == 8:
            item = gerar_fracao_exercicio(nivel)
            chave = (item["f1"], item["f2"], item["op_sym"])
            if chave in usadas:
                continue
            usadas.add(chave)
            exercicios.append({"id": id_q, "f1": item["f1"], "f2": item["f2"], "op_sym": item["op_sym"]})
            gabarito.append({
                "id": id_q,
                "op": f"{item['f1'].numerator}/{item['f1'].denominator} {item['op_sym']} {item['f2'].numerator}/{item['f2'].denominator}",
                "res": item["res_str"],
            })

        elif op == 9:
            item = gerar_potencia_raiz(nivel)
            if item["op_txt"] in usadas:
                continue
            usadas.add(item["op_txt"])
            item["id"] = id_q
            exercicios.append(item)
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        elif op == 10:
            item = gerar_decimal(nivel)
            if item["op_txt"] in usadas:
                continue
            usadas.add(item["op_txt"])
            item["id"] = id_q
            exercicios.append(item)
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        elif op == 11:
            item = gerar_porcentagem(nivel)
            if item["op_txt"] in usadas:
                continue
            usadas.add(item["op_txt"])
            item["id"] = id_q
            exercicios.append(item)
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        elif op == 12:
            item = gerar_regra_de_tres(nivel)
            if item["texto"] in usadas:
                continue
            usadas.add(item["texto"])
            exercicios.append({"id": id_q, "enunciado": item["texto"]})
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        elif op == 13:
            item = gerar_expressao(nivel)
            if item["expr"] in usadas:
                continue
            usadas.add(item["expr"])
            exercicios.append({"id": id_q, "expr": item["expr"]})
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        elif op == 14:
            item = gerar_equacao(nivel)
            if item["eq"] in usadas:
                continue
            usadas.add(item["eq"])
            exercicios.append({"id": id_q, "eq": item["eq"]})
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        elif op == 15:
            item = gerar_medidas(nivel)
            if item["enunciado"] in usadas:
                continue
            usadas.add(item["enunciado"])
            exercicios.append({"id": id_q, "enunciado": item["enunciado"]})
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        elif op == 16:
            item = gerar_geometria(nivel)
            if item["enunciado"] in usadas:
                continue
            usadas.add(item["enunciado"])
            exercicios.append({"id": id_q, "enunciado": item["enunciado"]})
            gabarito.append({"id": id_q, "op": item["op_txt"], "res": item["res"]})

        i += 1

    if op in (5, 17):
        sub = f"{len(exercicios)} questões variadas para copiar no caderno"
        html = criar_layout_horizontal(
            exercicios, nomes_ops[op], sub, nivel_label, gabarito,
            incluir_cabecalho=incluir_cabecalho, modo_gabarito=modo_gabarito
        )
    else:
        html = criar_layout_html(
            exercicios, nomes_ops[op], nivel_label, gabarito,
            incluir_cabecalho=incluir_cabecalho, modo_gabarito=modo_gabarito
        )

    nome_arquivo = f"exercicios_{nomes_arq[op]}_{nivel_slug}_{timestamp}.html"
    caminho = os.path.join(pasta, nome_arquivo)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html)

    caminho_gab = None
    if modo_gabarito == "separado":
        html_gab = criar_html_gabarito_separado(nomes_ops[op], nivel_label, gabarito)
        nome_gab = f"gabarito_{nomes_arq[op]}_{nivel_slug}_{timestamp}.html"
        caminho_gab = os.path.join(pasta, nome_gab)
        with open(caminho_gab, "w", encoding="utf-8") as f:
            f.write(html_gab)

    print("\n" + "=" * 60)
    print("  ✅ Arquivo(s) criado(s) com sucesso!")
    print(f"  📄 Atividade: {caminho}")
    if caminho_gab:
        print(f"  🔑 Gabarito:  {caminho_gab}")
    print()
    print("  Como imprimir / salvar como PDF:")
    print("  1. Abra o arquivo HTML no navegador")
    print("  2. Pressione Ctrl + P")
    print("  3. Escolha a impressora ou 'Salvar como PDF'")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
