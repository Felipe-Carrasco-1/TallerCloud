#!/bin/bash
# ============================================================
# Script de Despliegue - FastAPI en EC2 con Docker y RDS
# ============================================================
# Este script se ejecuta DENTRO de la instancia EC2 (Amazon Linux 2)
# después de conectarte por SSH.
#
# Uso:
#   1. Conéctate a tu EC2:  ssh -i tu-llave.pem ec2-user@<IP_PUBLICA_EC2>
#   2. Copia este script:   scp -i tu-llave.pem deploy.sh ec2-user@<IP_PUBLICA_EC2>:~
#   3. Ejecútalo:           chmod +x deploy.sh && ./deploy.sh
# ============================================================

set -e  # Detener el script si ocurre algún error

echo "=========================================="
echo " 1. Actualizando el sistema operativo..."
echo "=========================================="
sudo yum update -y

echo "=========================================="
echo " 2. Instalando Docker..."
echo "=========================================="
sudo yum install -y docker
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker ec2-user

echo "=========================================="
echo " 3. Instalando Git..."
echo "=========================================="
sudo yum install -y git

echo "=========================================="
echo " 4. Clonando el repositorio..."
echo "=========================================="
# IMPORTANTE: Reemplaza esta URL con la URL de tu repositorio Git
# Si tu repositorio es privado, usa HTTPS con token o SSH con llave
REPO_URL="https://github.com/TU_USUARIO/TU_REPOSITORIO.git"
APP_DIR="mi-api-fastapi"

if [ -d "$APP_DIR" ]; then
    echo "El directorio ya existe, actualizando..."
    cd $APP_DIR
    git pull
    cd ..
else
    git clone $REPO_URL $APP_DIR
fi

cd $APP_DIR

echo "=========================================="
echo " 5. Creando archivo .env con credenciales"
echo "=========================================="
cat > .env << 'EOF'
DB_USER=admin
DB_PASSWORD=Felipecarrasc18
DB_HOST=fastapi-db.ckz2my2q43gj.us-east-1.rds.amazonaws.com
DB_PORT=3306
DB_NAME=fastapi-db
EOF

echo "=========================================="
echo " 6. Construyendo la imagen Docker..."
echo "=========================================="
sudo docker build -t fastapi-rds-app .

echo "=========================================="
echo " 7. Deteniendo contenedor anterior (si existe)..."
echo "=========================================="
sudo docker stop fastapi-container 2>/dev/null || true
sudo docker rm fastapi-container 2>/dev/null || true

echo "=========================================="
echo " 8. Ejecutando el contenedor..."
echo "=========================================="
sudo docker run -d \
    --name fastapi-container \
    --env-file .env \
    -p 8000:8000 \
    --restart unless-stopped \
    fastapi-rds-app

echo "=========================================="
echo " 9. Verificando que el contenedor esté corriendo..."
echo "=========================================="
sleep 3
sudo docker ps
echo ""
echo "=========================================="
echo " Logs del contenedor:"
echo "=========================================="
sudo docker logs fastapi-container

echo ""
echo "============================================="
echo " ¡DESPLIEGUE COMPLETADO EXITOSAMENTE!"
echo "============================================="
echo ""
echo " Tu API está disponible en:"
echo "   http://$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4):8000"
echo ""
echo " Documentación Swagger:"
echo "   http://$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4):8000/docs"
echo ""
echo " Para ver los logs en tiempo real:"
echo "   sudo docker logs -f fastapi-container"
echo "============================================="
