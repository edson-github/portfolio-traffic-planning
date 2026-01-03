# ⚡ Quick Start - 5 Minutos

Comece a usar a automação AGORA.

## 🎯 Setup Rápido (5 minutos)

### 1. Clone e Install (2 min)

```bash
git clone https://github.com/seu-usuario/automacao-trafego-portfolio.git
cd automacao-trafego-portfolio
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure API Key (1 min)

```bash
cp .env.example .env
nano .env  # ou seu editor favorito
```

Adicione apenas isto:
```bash
ANTHROPIC_API_KEY=sk-ant-your-key-here
SITE_URL=https://seu-site.com
```

Obter key: https://console.anthropic.com → API Keys → Create

### 3. Test (1 min)

```bash
python scripts/test_api.py
```

Deve ver: ✅ API Connection Successful!

### 4. Gerar Primeiro Post (1 min)

```bash
python scripts/generate_linkedin_post.py \
  --topic "Database Optimization" \
  --key-points "Fast queries, Better indexes, Lower costs" \
  --link "https://edson-andrade.com.br/blog/db-optimization"
```

### 5. Ver Resultado

```bash
cat generated/linkedin/linkedin_*.txt
```

## 🚀 Pronto!

Você acabou de:
- ✅ Configurar automação
- ✅ Gerar primeiro post
- ✅ Economizar 30 minutos

---

## 📖 Próximos Passos

### Uso Diário (5 min/dia)

**Opção A: Modo Interativo**
```bash
python scripts/generate_linkedin_post.py
# Seguir prompts
```

**Opção B: Command-line**
```bash
python scripts/generate_linkedin_post.py \
  --topic "Seu Tópico" \
  --key-points "Ponto 1, Ponto 2, Ponto 3" \
  --link "https://seu-link.com"
```

### Uso Semanal (15 min/semana)

**Batch Generation (Domingo):**
```bash
# 1. Edite tópicos em scripts/batch_generate_posts.sh
nano scripts/batch_generate_posts.sh

# 2. Rode script
bash scripts/batch_generate_posts.sh

# 3. Review posts gerados
ls generated/batch_*

# 4. Schedule no Buffer
# (copiar e colar em buffer.com)
```

### Content Multiplier (1 conteúdo → 6+ formatos)

```bash
python scripts/content_multiplier.py \
  --title "AWS Migration Guide" \
  --url "https://edson-andrade.com.br/blog/aws-migration" \
  --summary "Complete step-by-step AWS migration" \
  --key-points "Planning, Execution, Optimization"

# Gera automaticamente:
# - LinkedIn post
# - Twitter thread
# - Dev.to intro
# - Newsletter snippet
# - Meta description
# - Reddit comment
```

---

## 💡 Comandos Mais Usados

```bash
# LinkedIn post
python scripts/generate_linkedin_post.py

# Twitter thread
python scripts/generate_twitter_thread.py

# Multi-formato
python scripts/content_multiplier.py

# Teste API
python scripts/test_api.py

# Batch semanal
bash scripts/batch_generate_posts.sh
```

---

## 🎯 Workflow Recomendado

**Domingo (15 min):**
1. Planejar tópicos da semana
2. Batch generate posts
3. Review e edit

**Segunda-Sexta (5 min/dia):**
1. Schedule post do dia no Buffer
2. Engage com comments
3. Track analytics

**Resultado:**
- 20 min/semana total
- 12+ posts/mês
- 500-1,000+ visitors/mês

---

## 🆘 Problemas?

**API não conecta:**
```bash
# Check .env
cat .env | grep ANTHROPIC_API_KEY

# Test connection
python scripts/test_api.py
```

**Module not found:**
```bash
# Activate venv
source venv/bin/activate

# Reinstall
pip install -r requirements.txt
```

**Post muito genérico:**
- Adicione mais detalhes em `--key-points`
- Use números específicos
- Mencione casos reais

---

## 📚 Documentação Completa

- **Setup detalhado**: `docs/SETUP_GUIDE.md`
- **Todos workflows**: `docs/workflows.md`
- **Troubleshooting**: `docs/troubleshooting.md`
- **API usage**: `docs/api_usage.md`

---

## ✨ Pronto para escalar!

Você tem tudo para:
- ✅ Gerar conteúdo em segundos
- ✅ Multiplicar reach em múltiplas plataformas
- ✅ Economizar 15-20h/semana
- ✅ 10x seu traffic orgânico

**Start now! 🚀**
