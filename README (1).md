# 📊 Cockpit SLA Operacional — CDDNPA

> Análise real dos SLAs contratuais da operação de Cross-Docking CDDNPA (ID Logistics) — Jan a Mai 2025.

---

## 🎯 O que é este projeto

Durante minha atuação como **Analista Administrativo/Logístico na ID Logistics**, fui responsável pelo monitoramento semanal dos SLAs contratuais dos clientes **Danone, Ferrero e Nutricia/Colog** na operação CDDNPA.

Este repositório reproduz o cockpit que eu operava, com dados reais de Jan–Mai 2025, em Python — traduzindo para código o trabalho que antes era feito manualmente em planilhas e apresentado em reuniões de performance mensais.

---

## 📈 Resultados reais documentados

| Indicador | Meta | Resultado |
|---|---|---|
| Avaria (Ferrero) | ≤ R$0,10/ton | **R$0,00 por 5 meses ✓** |
| Recebimento DNN | ≥ 95% | **99,97% – 100% ✓** |
| Expedição / Roteirização | ≥ 95% | **99,24% – 100% ✓** |
| Penalidades Operacionais | ≤ 2% | **0,00% todos os meses ✓** |
| Segurança | 0 acidentes | **1.933 dias sem afastamento ✓** |

---

## 🔧 O que o script gera

O arquivo `cockpit_sla_analise.py` produz um dashboard de 7 visualizações:

1. **KPI Cards** — 4 indicadores-chave em destaque
2. **Avaria por mês** — evolução vs. meta contratual (R$0,10/ton)
3. **Recebimento DNN** — % mensal vs. meta 95%
4. **Expedição / Roteirização** — % mensal com sinalização de desvio
5. **Veículos com atraso** — Recebimento vs. Expedição lado a lado
6. **Heatmap SLA** — Visão consolidada verde/vermelho de todos os indicadores
7. **Devolução % diária** — Picos identificados (21% em 02/05 e 15% em 21/05) vs. SLA 5%

---

## 🚀 Como executar

```bash
# Clone o repositório
git clone https://github.com/EmanoelInC/cockpit-sla-operacional.git
cd cockpit-sla-operacional

# Instale as dependências
pip install pandas matplotlib numpy

# Execute
python cockpit_sla_analise.py
```

O script salva `cockpit_sla_cddnpa.png` no diretório atual.

---

## 💡 Contexto: Por que isso importa

A lógica por trás deste cockpit é idêntica à **gestão de SLAs em TI (ITIL)**:

- Monitoramento contínuo de indicadores contratuais → *Service Level Monitoring*
- Identificação de causa raiz quando há desvio → *Problem Management*
- Plano de ação com responsável e prazo → *Change Management*
- Apresentação à fiscalização/cliente → *Service Reporting*

A diferença é o contexto: aqui eram pallets e caminhões. Em TI, são tickets e SLAs de disponibilidade. A disciplina é a mesma.

---

## 📂 Estrutura

```
cockpit-sla-operacional/
├── cockpit_sla_analise.py   # Script principal
├── cockpit_sla_cddnpa.png   # Dashboard gerado
└── README.md
```

---

*Autor: Emanoel Cavalcante · [linkedin.com/in/emanoel-cavalcante-admteclog](https://linkedin.com/in/emanoel-cavalcante-admteclog) · [emanoelinc.github.io](https://emanoelinc.github.io)*
