# 🚀 Setup Guide - Automação de Tráfego

Guia completo para configurar e começar a usar a automação.

## 📋 Pré-requisitos

- Python 3.9 ou superior
- Conta Anthropic (Claude API)
- Git (para clonar o repo)

## 🔧 Instalação Passo a Passo

### 1. Clone o Repositório

```bash
git clone https://github.com/seu-usuario/automacao-trafego-portfolio.git
cd automacao-trafego-portfolio
```

### 2. Criar Virtual Environment

```bash
# Criar venv
python3 -m venv venv

# Ativar venv
# Linux/Mac:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar API Keys

```bash
# Copiar template
cp .env.example .env

# Editar .env (use seu editor favorito)
nano .env
# ou
code .env
```

**Obrigatório configurar:**
```bash
ANTHROPIC_API_KEY=sk-ant-your-key-here
SITE_URL=https://seu-site.com
```

**Opcional (mas recomendado):**
```bash
BUFFER_API_KEY=your-buffer-key
MAKE_WEBHOOK_URL=https://hook.make.com/xxx
```

### 5. Testar Instalação

```bash
python scripts/test_api.py
```

Você deve ver:
```
✅ API Connection Successful!
✅ Content generation working!
```

## 🎯 Primeiro Uso

### Gerar Primeiro Post LinkedIn

```bash
python scripts/generate_linkedin_post.py
```

Siga o modo interativo:
1. Digite o tópico
2. Adicione key points (um por linha, Enter 2x quando terminar)
3. Cole o link do blog
4. Aguarde geração

### Ver Resultado

```bash
ls generated/linkedin/
cat generated/linkedin/linkedin_*.txt
```

## 🔑 Obter API Keys

### Claude API (Obrigatório)

1. Ir para https://console.anthropic.com
2. Sign up ou Login
3. Settings → API Keys
4. Create Key
5. Copiar key (começa com `sk-ant-`)
6. Colar em `.env`

**Pricing:**
- $3 por 1M tokens de input
- $15 por 1M tokens de output
- ~1,000 posts = $5-10

### Buffer (Opcional)

1. Ir para https://buffer.com/developers
2. Create Application
3. Get Access Token
4. Colar em `.env`

**Free Tier:**
- 3 social accounts
- Unlimited scheduled posts

### Make.com (Opcional)

1. Signup em https://make.com
2. Create scenario
3. Add Webhook trigger
4. Copy webhook URL
5. Colar em `.env`

**Free Tier:**
- 1,000 operations/month
- Sufficient para começar

## 📊 Estrutura de Diretórios

```
automacao-trafego-portfolio/
├── config/              # Configurações
├── scripts/             # Scripts Python
├── prompts/             # Templates de prompts
├── generated/           # Conteúdo gerado (git-ignored)
│   ├── linkedin/
│   ├── twitter/
│   └── multiplier/
├── logs/                # Logs (git-ignored)
└── docs/                # Documentação
```

## 🎓 Tutoriais Rápidos

### Tutorial 1: LinkedIn Post

```bash
# Modo direto (command-line)
python scripts/generate_linkedin_post.py \
  --topic "Database Optimization" \
  --key-points "Query tuning, Indexing, Statistics" \
  --link "https://edson-andrade.com.br/blog/db-optimization"

# Resultado em: generated/linkedin/
```

### Tutorial 2: Twitter Thread

```bash
python scripts/generate_twitter_thread.py \
  --title "Complete PostgreSQL Guide" \
  --url "https://edson-andrade.com.br/blog/postgres-guide" \
  --summary "Comprehensive guide covering installation to optimization"

# Resultado em: generated/twitter/
```

### Tutorial 3: Content Multiplier (1 → Many)

```bash
python scripts/content_multiplier.py \
  --title "AWS Migration" \
  --url "https://edson-andrade.com.br/blog/aws-migration" \
  --summary "Step-by-step AWS migration guide" \
  --key-points "Planning, Execution, Optimization"

# Resultado em: generated/multiplier/
```

## 🔧 Troubleshooting

### Erro: "ANTHROPIC_API_KEY not configured"

**Solução:**
```bash
# Verificar se .env existe
ls -la .env

# Se não existir:
cp .env.example .env

# Editar e adicionar sua key
nano .env
```

### Erro: "ModuleNotFoundError: No module named 'anthropic'"

**Solução:**
```bash
# Verificar se venv está ativado
which python
# Deve mostrar: /path/to/venv/bin/python

# Se não estiver ativado:
source venv/bin/activate

# Reinstalar requirements
pip install -r requirements.txt
```

### Erro: "Rate limit exceeded"

**Solução:**
- Aguardar alguns minutos
- Verificar uso em https://console.anthropic.com
- Considerar upgrade de plan

### Posts ficam muito genéricos

**Solução:**
- Adicionar mais detalhes em `--key-points`
- Usar números específicos
- Mencionar casos reais
- Editar prompt template em `config/prompts.py`

## 📈 Próximos Passos

Após setup básico:

1. **Gerar conteúdo semanal**
   ```bash
   # Criar script batch
   bash scripts/batch_generate_posts.sh
   ```

2. **Configurar Buffer** (agendamento automático)
   - Conectar LinkedIn/Twitter
   - Importar posts gerados
   - Agendar horários

3. **Setup Analytics**
   - Copiar Google Sheet template
   - Conectar Google Analytics
   - Configurar weekly reports

4. **Make.com Workflows**
   - Importar scenarios da pasta `make-scenarios/`
   - Conectar APIs
   - Ativar workflows

## 🎯 Checklist de Setup

```
✅ Python 3.9+ instalado
✅ Repo clonado
✅ Virtual environment criado
✅ Dependencies instaladas
✅ .env configurado com API key
✅ Teste de API passou
✅ Primeiro post gerado
✅ Buffer conectado (opcional)
✅ Make.com configurado (opcional)
✅ Google Sheet template copiado (opcional)
```

## 💡 Dicas

1. **Organize geração de conteúdo**
   - Defina tópicos semanais
   - Batch generate no domingo
   - Schedule durante a semana

2. **Customize prompts**
   - Edite `config/prompts.py`
   - Teste variações
   - Itere baseado em performance

3. **Track performance**
   - Use Google Sheet dashboard
   - Monitor engagement
   - Ajuste estratégia

4. **Backup conteúdo**
   - Posts gerados ficam em `generated/`
   - Faça backup periódico
   - Version control de prompts

## 🆘 Suporte

Problemas não resolvidos?

1. Check `docs/troubleshooting.md`
2. Review logs em `logs/automation.log`
3. Open issue no GitHub
4. Contact via LinkedIn

---

**Pronto para começar! 🚀**

Next: Read `docs/workflows.md` to understand automation workflows.
