#!/bin/bash

# ================================================================
# BATCH POST GENERATOR
# Gera posts para a semana toda de uma vez
# ================================================================

set -e  # Exit on error

echo "🚀 Batch Post Generator"
echo "======================="
echo ""

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "⚠️  Virtual environment not activated"
    echo "Run: source venv/bin/activate"
    exit 1
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found"
    echo "Run: cp .env.example .env"
    exit 1
fi

# Create output directory for this batch
BATCH_DIR="generated/batch_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$BATCH_DIR"

echo "📁 Output directory: $BATCH_DIR"
echo ""

# ================================================================
# CONFIGURAÇÃO: EDITE AQUI SEUS TÓPICOS DA SEMANA
# ================================================================

# POST 1 - Segunda-feira
TOPIC_1="PostgreSQL Query Optimization"
POINTS_1="Use EXPLAIN ANALYZE for diagnostics
Create appropriate indexes
Update statistics with ANALYZE command
Example: 10s to 100ms improvement"
LINK_1="https://edson-andrade.com.br/blog/postgres-optimization"

# POST 2 - Quarta-feira
TOPIC_2="AWS Cost Optimization"
POINTS_2="Right-size RDS instances
Implement query optimization
Add Redis caching layer
Result: 89% cost reduction"
LINK_2="https://edson-andrade.com.br/blog/cost-optimization"

# POST 3 - Sexta-feira
TOPIC_3="ETL Pipeline Monitoring"
POINTS_3="Error handling strategies
Slack alert integration
Health check dashboard
Prevent 95% of failures"
LINK_3="https://edson-andrade.com.br/blog/etl-monitoring"

# ================================================================
# GERAÇÃO DOS POSTS
# ================================================================

echo "Generating Post 1: $TOPIC_1"
echo "----------------------------"
python scripts/generate_linkedin_post.py \
  --topic "$TOPIC_1" \
  --key-points "$POINTS_1" \
  --link "$LINK_1" \
  --no-save

# Move generated file to batch directory
mv generated/linkedin/linkedin_*.txt "$BATCH_DIR/post1_linkedin_monday.txt" 2>/dev/null || true

echo ""
echo "✅ Post 1 complete"
echo ""
sleep 2

echo "Generating Post 2: $TOPIC_2"
echo "----------------------------"
python scripts/generate_linkedin_post.py \
  --topic "$TOPIC_2" \
  --key-points "$POINTS_2" \
  --link "$LINK_2" \
  --no-save

mv generated/linkedin/linkedin_*.txt "$BATCH_DIR/post2_linkedin_wednesday.txt" 2>/dev/null || true

echo ""
echo "✅ Post 2 complete"
echo ""
sleep 2

echo "Generating Post 3: $TOPIC_3"
echo "----------------------------"
python scripts/generate_linkedin_post.py \
  --topic "$TOPIC_3" \
  --key-points "$POINTS_3" \
  --link "$LINK_3" \
  --no-save

mv generated/linkedin/linkedin_*.txt "$BATCH_DIR/post3_linkedin_friday.txt" 2>/dev/null || true

echo ""
echo "✅ Post 3 complete"
echo ""

# ================================================================
# GERAR TWITTER THREADS (OPCIONAL)
# ================================================================

read -p "Generate Twitter threads too? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Generating Twitter Thread 1..."
    python scripts/generate_twitter_thread.py \
      --title "$TOPIC_1" \
      --url "$LINK_1" \
      --summary "Complete guide to PostgreSQL query optimization" \
      --no-save
    
    mv generated/twitter/twitter_*.txt "$BATCH_DIR/thread1_twitter.txt" 2>/dev/null || true
    echo "✅ Thread 1 complete"
fi

# ================================================================
# SUMMARY
# ================================================================

echo ""
echo "======================================"
echo "🎉 Batch Generation Complete!"
echo "======================================"
echo ""
echo "Generated files:"
ls -lh "$BATCH_DIR"
echo ""
echo "📁 Location: $BATCH_DIR"
echo ""
echo "Next steps:"
echo "1. Review generated posts"
echo "2. Edit if needed"
echo "3. Schedule in Buffer"
echo "4. Track performance"
echo ""
echo "✨ Happy posting!"
