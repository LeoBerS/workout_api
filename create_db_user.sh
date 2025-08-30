
#!/bin/bash

# Script para criar usuário e banco de dados PostgreSQL

# Executar comandos SQL via psql
sudo -u postgres psql <<EOF
CREATE USER workout WITH PASSWORD 'workout';
CREATE DATABASE workout OWNER workout;
GRANT ALL PRIVILEGES ON DATABASE workout TO workout;
EOF

echo "Usuário e banco de dados 'workout' criados com sucesso."
