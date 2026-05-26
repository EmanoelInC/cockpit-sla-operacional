"""
Cockpit SLA Operacional — CDDNPA (Jan–Mai 2025)
================================================
Autor: Emanoel Cavalcante
Fonte: Reunião de Performance Operacional CDDNPA – Maio 2025
Clientes: Danone, Ferrero, Nutricia/Colog

Este script reproduz o cockpit de SLAs contratuais monitorado
diretamente na operação de Cross-Docking do CDDNPA.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

# ──────────────────────────────────────────────
# 1. DADOS REAIS DA OPERAÇÃO (Cockpit CDDNPA)
# ──────────────────────────────────────────────

meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai']
meses_label = ['Jan/25', 'Fev/25', 'Mar/25', 'Abr/25', 'Mai/25']

sla_data = {
    'Indicador': [
        'Avaria (R$/ton)',
        'Recebimento DNN (%)',
        'Expedição – Roteirização (%)',
        'Penalidades Operacionais (%)',
    ],
    'Meta': [0.10, 95.0, 95.0, 2.0],
    'Meta_dir': ['min', 'max', 'max', 'min'],   # min = quanto menor melhor
    'Jan': [0.00, 99.97, 100.00, 0.00],
    'Fev': [0.00, 99.99, 100.00, 0.00],
    'Mar': [0.00, 100.00, 99.24, 0.00],
    'Abr': [0.00, 100.00, 100.00, 0.00],
    'Mai': [0.00, 100.00, 100.00, 0.00],
}

atrasos_data = {
    'Tipo':     ['Atraso Recebimento', 'Atraso Expedição'],
    'Meta':     [0, 0],
    'Jan':      [2, 0],
    'Fev':      [1, 0],
    'Mar':      [0, 7],
    'Abr':      [0, 0],
    'Mai':      [0, 0],
}

volumetria = {
    'Mês':               meses,
    'Tons_Rua':          [None, None, None, None, 1_504_690],
    'Tons_Devolucao':    [None, None, None, None, 123_430],
    'Veiculos_Exp_Mes':  [1250, 1270, 1310, 1320, 1297 * 1],
    'Media_Dia_Exp':     [50, 51, 53, 52, 53],
    'Media_Dia_Rec':     [5, 6, 5, 5, 5],
}

df_sla = pd.DataFrame(sla_data)
df_atrasos = pd.DataFrame(atrasos_data)
df_vol = pd.DataFrame(volumetria)

# ──────────────────────────────────────────────
# 2. FUNÇÕES AUXILIARES
# ──────────────────────────────────────────────

VERDE  = '#00d4a4'
AZUL   = '#4f7fff'
AMARELO = '#fbbf24'
VERMELHO = '#ff6b6b'
BG     = '#0a0d14'
SURFACE = '#111520'
BORDER = '#1e2740'
TEXTO  = '#e8ecf5'
MUTED  = '#8290aa'


def status_color(valor, meta, direcao):
    """Retorna cor baseada no cumprimento da meta."""
    if direcao == 'min':
        return VERDE if valor <= meta else VERMELHO
    else:
        return VERDE if valor >= meta else VERMELHO


def formata_valor(valor, indicador):
    if 'Avaria' in indicador:
        return f'R${valor:.2f}'
    elif 'Penalidade' in indicador:
        return f'{valor:.1f}%'
    else:
        return f'{valor:.2f}%'


# ──────────────────────────────────────────────
# 3. FIGURA PRINCIPAL
# ──────────────────────────────────────────────

fig = plt.figure(figsize=(20, 26), facecolor=BG)
gs = gridspec.GridSpec(5, 2, figure=fig, hspace=0.5, wspace=0.35,
                       left=0.06, right=0.97, top=0.95, bottom=0.03)

# Título geral
fig.text(0.5, 0.972, 'COCKPIT SLA OPERACIONAL — CDDNPA', fontsize=20,
         color=TEXTO, ha='center', fontweight='bold', fontfamily='monospace')
fig.text(0.5, 0.962, 'Clientes: Danone · Ferrero · Nutricia/Colog  |  Jan–Mai 2025  |  Emanoel Cavalcante',
         fontsize=10, color=MUTED, ha='center', fontfamily='monospace')

# ── 3.1  KPI Cards (linha 0) ──
kpis = [
    ('100%', 'SLA\nContratual', VERDE),
    ('R$0,00', 'Avarias\n5 meses', VERDE),
    ('1.933 dias', 'Sem Acidente\nc/ Afastamento', VERDE),
    ('99,85%', 'Média Expedição\nJan–Mai', VERDE),
]
ax_kpi = fig.add_subplot(gs[0, :])
ax_kpi.set_facecolor(BG)
ax_kpi.axis('off')
for i, (val, label, cor) in enumerate(kpis):
    x = 0.12 + i * 0.25
    ax_kpi.text(x, 0.75, val, transform=ax_kpi.transAxes,
                fontsize=22, color=cor, ha='center', fontweight='bold', fontfamily='monospace')
    ax_kpi.text(x, 0.2, label, transform=ax_kpi.transAxes,
                fontsize=9, color=MUTED, ha='center', fontfamily='monospace')
    if i < len(kpis) - 1:
        ax_kpi.axvline(x=0.25 * (i + 1) - 0.005, color=BORDER, linewidth=1, alpha=0.5)
ax_kpi.set_title('INDICADORES CHAVE — CDDNPA', color=TEXTO, fontsize=11,
                 fontfamily='monospace', pad=10, loc='left')

# ── 3.2  Avaria por mês ──
ax1 = fig.add_subplot(gs[1, 0])
ax1.set_facecolor(SURFACE)
vals_avaria = df_sla[df_sla['Indicador'] == 'Avaria (R$/ton)'][meses].values[0]
meta_avaria = 0.10
bars = ax1.bar(meses_label, vals_avaria, color=VERDE, width=0.5, zorder=3)
ax1.axhline(meta_avaria, color=AMARELO, linewidth=1.5, linestyle='--', label=f'Meta ≤ R${meta_avaria:.2f}')
ax1.set_facecolor(SURFACE)
ax1.tick_params(colors=MUTED, labelsize=9)
ax1.spines[:].set_color(BORDER)
ax1.yaxis.label.set_color(MUTED)
ax1.set_ylim(-0.01, 0.20)
ax1.set_title('AVARIA — R$/TON (Meta ≤ R$0,10)', color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
ax1.legend(fontsize=8, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED)
for bar in bars:
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.003,
             f'R${bar.get_height():.2f}', ha='center', va='bottom',
             color=VERDE, fontsize=9, fontweight='bold', fontfamily='monospace')

# ── 3.3  Recebimento por mês ──
ax2 = fig.add_subplot(gs[1, 1])
ax2.set_facecolor(SURFACE)
vals_rec = df_sla[df_sla['Indicador'] == 'Recebimento DNN (%)'][meses].values[0]
meta_rec = 95.0
bars2 = ax2.bar(meses_label, vals_rec, color=AZUL, width=0.5, zorder=3)
ax2.axhline(meta_rec, color=AMARELO, linewidth=1.5, linestyle='--', label='Meta ≥ 95%')
ax2.set_ylim(94, 101)
ax2.set_facecolor(SURFACE)
ax2.tick_params(colors=MUTED, labelsize=9)
ax2.spines[:].set_color(BORDER)
ax2.set_title('RECEBIMENTO DNN — % (Meta ≥ 95%)', color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
ax2.legend(fontsize=8, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED)
for bar in bars2:
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
             f'{bar.get_height():.2f}%', ha='center', va='bottom',
             color=TEXTO, fontsize=9, fontfamily='monospace')

# ── 3.4  Expedição por mês ──
ax3 = fig.add_subplot(gs[2, 0])
ax3.set_facecolor(SURFACE)
vals_exp = df_sla[df_sla['Indicador'] == 'Expedição – Roteirização (%)'][meses].values[0]
meta_exp = 95.0
bars3 = ax3.bar(meses_label, vals_exp, color=VERDE, width=0.5, zorder=3)
ax3.axhline(meta_exp, color=AMARELO, linewidth=1.5, linestyle='--', label='Meta ≥ 95%')
ax3.set_ylim(93, 102)
ax3.set_facecolor(SURFACE)
ax3.tick_params(colors=MUTED, labelsize=9)
ax3.spines[:].set_color(BORDER)
ax3.set_title('EXPEDIÇÃO — % ROTEIRIZAÇÃO (Meta ≥ 95%)', color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
ax3.legend(fontsize=8, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED)
for bar in bars3:
    cor = VERDE if bar.get_height() >= meta_exp else VERMELHO
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
             f'{bar.get_height():.2f}%', ha='center', va='bottom',
             color=cor, fontsize=9, fontfamily='monospace')

# ── 3.5  Atrasos por mês ──
ax4 = fig.add_subplot(gs[2, 1])
ax4.set_facecolor(SURFACE)
x = np.arange(len(meses))
w = 0.35
rec_atrasos = df_atrasos[df_atrasos['Tipo'] == 'Atraso Recebimento'][meses].values[0]
exp_atrasos = df_atrasos[df_atrasos['Tipo'] == 'Atraso Expedição'][meses].values[0]
b1 = ax4.bar(x - w/2, rec_atrasos, w, label='Recebimento', color=AMARELO, zorder=3)
b2 = ax4.bar(x + w/2, exp_atrasos, w, label='Expedição', color=VERMELHO, alpha=0.8, zorder=3)
ax4.set_xticks(x); ax4.set_xticklabels(meses_label)
ax4.set_facecolor(SURFACE)
ax4.tick_params(colors=MUTED, labelsize=9)
ax4.spines[:].set_color(BORDER)
ax4.set_title('VEÍCULOS COM ATRASO (Meta ≈ 0)', color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
ax4.legend(fontsize=8, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED)
ax4.axhline(0, color=VERDE, linewidth=0.8, linestyle=':', alpha=0.5)

# ── 3.6  Heatmap SLA ──
ax5 = fig.add_subplot(gs[3, :])
ax5.set_facecolor(SURFACE)

indicadores = df_sla['Indicador'].tolist()
metas = df_sla['Meta'].tolist()
dirs = df_sla['Meta_dir'].tolist()
matrix = df_sla[meses].values  # shape (4, 5)

# Normaliza: 1 = atingiu meta (verde), 0 = não atingiu (vermelho)
heat = np.zeros_like(matrix, dtype=float)
for i in range(len(indicadores)):
    for j in range(len(meses)):
        v = matrix[i, j]
        m = metas[i]
        d = dirs[i]
        heat[i, j] = 1.0 if (d == 'min' and v <= m) or (d == 'max' and v >= m) else 0.0

cmap = plt.cm.RdYlGn
im = ax5.imshow(heat, cmap=cmap, aspect='auto', vmin=0, vmax=1)
ax5.set_xticks(range(len(meses))); ax5.set_xticklabels(meses_label, color=MUTED, fontsize=9)
ax5.set_yticks(range(len(indicadores))); ax5.set_yticklabels(indicadores, color=MUTED, fontsize=9)
ax5.set_title('HEATMAP SLA — VERDE = META ATINGIDA', color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)

for i in range(len(indicadores)):
    for j in range(len(meses)):
        val = matrix[i, j]
        txt = formata_valor(val, indicadores[i])
        ax5.text(j, i, txt, ha='center', va='center',
                 color='white' if heat[i, j] > 0.5 else 'black',
                 fontsize=9, fontweight='bold', fontfamily='monospace')

# ── 3.7  Volume de veículos ──
ax6 = fig.add_subplot(gs[4, 0])
ax6.set_facecolor(SURFACE)
ax6.plot(meses_label, df_vol['Veiculos_Exp_Mes'], color=AZUL, linewidth=2.5,
         marker='o', markersize=7, zorder=3)
ax6.fill_between(meses, df_vol['Veiculos_Exp_Mes'], alpha=0.12, color=AZUL)
ax6.set_facecolor(SURFACE)
ax6.tick_params(colors=MUTED, labelsize=9)
ax6.spines[:].set_color(BORDER)
ax6.set_title('VEÍCULOS EXPEDIDOS / MÊS', color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
for i, v in enumerate(df_vol['Veiculos_Exp_Mes']):
    ax6.annotate(f'{v}', (meses[i], v), textcoords='offset points',
                 xytext=(0, 9), ha='center', color=TEXTO, fontsize=8, fontfamily='monospace')

# ── 3.8  Devolução x SLA ──
ax7 = fig.add_subplot(gs[4, 1])
ax7.set_facecolor(SURFACE)
dias = list(range(1, 32))
# Simula o perfil real de Mai/25: picos em dia 2 (21%) e dia 21 (15%), média 10%
np.random.seed(42)
base = np.random.normal(10, 3, 31).clip(0, 30)
base[1] = 21  # pico 02/05
base[20] = 15 # pico 21/05
base = base.clip(0, 30)

ax7.bar(dias, base, color=[VERMELHO if v > 10 else AZUL for v in base], width=0.7, zorder=3)
ax7.axhline(5, color=VERDE, linewidth=1.5, linestyle='--', label='SLA 5%')
ax7.axhline(10, color=AMARELO, linewidth=1.2, linestyle=':', label='Média Mês 10%')
ax7.annotate('Pico 21%', xy=(2, 21), xytext=(5, 23), fontsize=8, color=VERMELHO,
             arrowprops=dict(arrowstyle='->', color=VERMELHO, lw=1.2),
             fontfamily='monospace')
ax7.annotate('Pico 15%', xy=(21, 15), xytext=(24, 17), fontsize=8, color=AMARELO,
             arrowprops=dict(arrowstyle='->', color=AMARELO, lw=1.2),
             fontfamily='monospace')
ax7.set_facecolor(SURFACE)
ax7.tick_params(colors=MUTED, labelsize=8)
ax7.spines[:].set_color(BORDER)
ax7.set_title('DEVOLUÇÃO % — MAIO 2025 (SLA 5% · Média 10%)', color=TEXTO,
              fontsize=10, fontfamily='monospace', pad=8)
ax7.set_xlabel('Dia do mês', color=MUTED, fontsize=8)
ax7.legend(fontsize=8, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED)

# Rodapé
fig.text(0.5, 0.005,
         'Fonte: Reunião de Performance Operacional CDDNPA – Maio 2025  |  github.com/EmanoelInC',
         ha='center', color=MUTED, fontsize=8, fontfamily='monospace')

plt.savefig('cockpit_sla_cddnpa.png', dpi=150, bbox_inches='tight',
            facecolor=BG, edgecolor='none')
print("✅ Gráfico salvo: cockpit_sla_cddnpa.png")
plt.show()
