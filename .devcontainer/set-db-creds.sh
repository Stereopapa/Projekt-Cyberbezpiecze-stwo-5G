#!/bin/bash


if [ -f .env ]; then
    read -p ".env already exists. Continue? (Y/n): " confirm && [[ $confirm == [yY] || $confirm == [yY][eE][sS] ]] || exit 1
fi

read -p "DB username: " USER

if [ -z "$USER" ]; then
    echo "Username is empty. Using default value (dev)"
    USER="dev"
fi

PASSWORD=""
read -s -p "DB password: " PASSWORD
echo ""

while [ -z "$PASSWORD" ]
do
    echo "Password cannot be empty"
    read -s -p "DB password: " PASSWORD
    echo ""
done

echo "Writing .env file"
cp .env.example .env
sed -i.bak -r "s/^POSTGRES_USER=.*/POSTGRES_USER=${USER}/" .env
sed -i.bak -r "s/^POSTGRES_PASSWORD=.*/POSTGRES_PASSWORD=${PASSWORD}/" .env

rm -f .env.bak

echo "User: ${USER}"
echo "Password: ${PASSWORD}"
