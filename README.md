# 🤖 Automação de Tráfego - Portfolio Marketing

Sistema completo de automação para divulgação orgânica multicanal do portfolio.

## 🎯 Objetivo

Automatizar 85% das tarefas de marketing digital, economizando 15-20 horas/semana:
- ✅ Geração de variações de conteúdo (LinkedIn, Twitter, Dev.to)
- ✅ Agendamento automático de posts
- ✅ Cross-posting entre plataformas
- ✅ Tracking de analytics
- ✅ Relatórios semanais automáticos

## 📊 ROI

- **Tempo economizado**: 60 horas/mês
- **Custo**: $84/mês (tools)
- **ROI**: 53x

## 🛠️ Stack

- **Python 3.9+**: Scripts de automação
- **Claude API**: Geração de conteúdo
- **Make.com**: Workflow automation
- **Buffer**: Social media scheduling
- **Google Sheets**: Analytics dashboard

## 🚀 Quick Start

```bash
# 1. Clone repo
git clone https://github.com/seu-usuario/automacao-trafego-portfolio.git
cd automacao-trafego-portfolio

# 2. Setup Python environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment variables
cp .env.example .env
# Editar .env com suas API keys

# 5. Test API connection
python scripts/test_api.py

# 6. Generate first post
python scripts/generate_linkedin_post.py \
  --topic "PostgreSQL Optimization" \
  --key-points "EXPLAIN ANALYZE, Indexes, Statistics" \
  --link "https://edson-andrade.com.br/blog/postgres-optimization"
```

## 📁 Estrutura do Projeto

```
automacao-trafego-portfolio/
├── README.md                      # Este arquivo
├── requirements.txt               # Python dependencies
├── .env.example                   # Template de variáveis de ambiente
├── .gitignore                     # Arquivos ignorados
│
├── config/
│   ├── __init__.py
│   ├── settings.py               # Configurações centralizadas
│   └── prompts.py                # Prompts reutilizáveis
│
├── scripts/
│   ├── __init__.py
│   ├── test_api.py               # Teste de conexão Claude API
│   ├── generate_linkedin_post.py # Gerar posts LinkedIn
│   ├── generate_twitter_thread.py# Gerar Twitter threads
│   ├── content_multiplier.py     # 1 conteúdo → múltiplos formatos
│   ├── engagement_helper.py      # Sugestões de respostas
│   └── batch_generator.py        # Geração em lote
│
├── prompts/
│   ├── linkedin_post.md          # Template LinkedIn
│   ├── twitter_thread.md         # Template Twitter
│   ├── content_multiplier.md    # Template multi-formato
│   ├── engagement_response.md    # Template respostas
│   └── meta_description.md       # Template SEO
│
├── templates/
│   ├── post_template.txt         # Template texto
│   └── weekly_report.html        # Template email report
│
├── generated/
│   ├── linkedin/                 # Posts gerados (LinkedIn)
│   ├── twitter/                  # Threads geradas (Twitter)
│   └── archive/                  # Backup de posts publicados
│
├── make-scenarios/               # Make.com workflows (JSON export)
│   ├── blog-to-social.json
│   ├── content-multiplier.json
│   └── analytics-tracker.json
│
├── google-sheets/
│   ├── apps-script/              # Google Apps Script code
│   │   ├── analytics_tracker.gs
│   │   ├── weekly_report.gs
│   │   └── triggers.gs
│   └── template_link.txt         # Link para Google Sheet template
│
├── docs/
│   ├── setup_guide.md            # Guia de setup detalhado
│   ├── workflows.md              # Documentação de workflows
│   ├── troubleshooting.md        # Resolução de problemas
│   └── api_usage.md              # Como usar cada script
│
└── utils/
    ├── __init__.py
    ├── file_manager.py           # Gerenciamento de arquivos
    ├── logger.py                 # Logging
    └── validators.py             # Validações
```

## 📝 Workflows Disponíveis

### 1. LinkedIn Post Generation
```bash
python scripts/generate_linkedin_post.py \
  --topic "Database Migration" \
  --key-points "Zero downtime, AWS DMS, Testing" \
  --link "https://edson-andrade.com.br/blog/db-migration"
```

### 2. Twitter Thread
```bash
python scripts/generate_twitter_thread.py \
  --blog-url "https://edson-andrade.com.br/blog/postgres-optimization" \
  --title "PostgreSQL Optimization Guide"
```

### 3. Content Multiplier (1 → Many)
```bash
python scripts/content_multiplier.py \
  --source "blog-post-title" \
  --formats linkedin,twitter,devto,newsletter
```

### 4. Batch Generation (Week)
```bash
bash scripts/batch_generate_posts.sh
```

## 🔧 Configuração

### 1. API Keys Necessárias

```bash
# Claude API (obrigatório)
ANTHROPIC_API_KEY=sk-ant-xxx

# Buffer (opcional, para auto-scheduling)
BUFFER_API_KEY=xxx

# Make.com (opcional, para workflows)
MAKE_WEBHOOK_URL=https://hook.make.com/xxx

# Google Analytics (opcional, para tracking)
GOOGLE_ANALYTICS_PROPERTY_ID=properties/xxx
```

### 2. Obter API Keys

**Claude API:**
1. Ir para https://console.anthropic.com
2. Create API Key
3. Copiar para .env

**Buffer:**
1. Ir para https://buffer.com/developers
2. Create App
3. Get Access Token

**Make.com:**
1. Signup em https://make.com
2. Create scenario
3. Get webhook URL

## 📊 Analytics Dashboard

Template Google Sheets disponível em: `google-sheets/template_link.txt`

Features:
- ✅ Daily metrics auto-update
- ✅ Weekly reports via email
- ✅ Trend calculations
- ✅ Goal tracking

## 🤖 Make.com Scenarios

Workflows pré-configurados em `make-scenarios/`:

1. **blog-to-social.json**: Blog RSS → LinkedIn/Twitter/Dev.to
2. **content-multiplier.json**: 1 conteúdo → múltiplos formatos
3. **analytics-tracker.json**: Track metrics → Google Sheets

### Import para Make.com:
1. Login em https://make.com
2. Scenarios → Import
3. Upload JSON file
4. Configure connections

## 📈 Métricas de Sucesso

### Fase 1 (30 dias)
- 500-1,000 site visitors
- 50+ new connections
- 10+ engaged readers

### Fase 2 (60 dias)
- 1,000-2,500 site visitors
- 100+ new connections
- 3-5 inbound inquiries

### Fase 3 (90 dias)
- 2,500-5,000 site visitors
- 150+ new connections
- 1-2 projects closed

## 🔒 Segurança

- ✅ `.env` nunca commitado (git ignored)
- ✅ API keys rotacionadas mensalmente
- ✅ Logs sanitizados (sem dados sensíveis)
- ✅ Rate limiting implementado

## 🐛 Troubleshooting

Veja `docs/troubleshooting.md` para problemas comuns.

**Quick fixes:**
```bash
# API não conecta
python scripts/test_api.py

# Permission denied
chmod +x scripts/*.py

# Dependencies missing
pip install -r requirements.txt --upgrade
```

## 📚 Documentação Adicional

- [Setup Guide](docs/setup_guide.md) - Setup passo a passo
- [Workflows](docs/workflows.md) - Como cada workflow funciona
- [API Usage](docs/api_usage.md) - Exemplos de uso das APIs
- [Troubleshooting](docs/troubleshooting.md) - Problemas comuns

## 🤝 Contribuindo

Este é um projeto pessoal, mas sugestões são bem-vindas!

1. Fork o repo
2. Crie branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 Licença

MIT License - veja LICENSE file para detalhes

## 🙋‍♂️ Autor

**Edson Andrade**
- Portfolio: https://edson-andrade.com.br
- LinkedIn: https://linkedin.com/in/edson-andrade
- Email: edson@edson-andrade.com.br

## 🎯 Roadmap

- [x] LinkedIn post generation
- [x] Twitter thread generation
- [x] Content multiplier
- [x] Analytics tracking
- [ ] Instagram carousel generator
- [ ] Video script generator
- [ ] A/B testing automation
- [ ] ML-powered optimization

---

**⚡ Start automating today!**

Questions? Open an issue or reach out on LinkedIn.
