#!/bin/bash
# Deploy script untuk shared hosting
# Pastikan SSH access tersedia

echo "================================"
echo "Desa Digital - Deploy to Production"
echo "================================"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ Error: .env file tidak ditemukan!"
    echo "Copy .env.example ke .env dan isi dengan konfigurasi production"
    exit 1
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source ~/virtualenv/desa_digital/bin/activate

# Install/Update dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Run migrations
echo "🗄️  Running database migrations..."
python manage.py migrate --settings=config.settings_prod

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput --settings=config.settings_prod

# Create necessary directories
echo "📂 Creating directories..."
mkdir -p public_html/static
mkdir -p public_html/media
mkdir -p logs

# Set permissions
echo "🔒 Setting permissions..."
chmod 755 public_html/static
chmod 755 public_html/media
chmod 755 logs

# Restart Passenger
echo "🔄 Restarting application..."
touch passenger_wsgi.py

echo ""
echo "================================"
echo "✅ Deployment completed!"
echo "================================"
echo ""
echo "Test your website:"
echo "Frontend: http://yourdomain.com/"
echo "Backend:  http://yourdomain.com/backend/"
echo ""
echo "Check logs if there are issues:"
echo "tail -f ~/desa_digital/logs/django_error.log"
