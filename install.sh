#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ $EUID == 0 ]] || { echo 'Запустите с sudo'; exit 1; }
source /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.* ]] || { echo 'Нужна Ubuntu 24'; exit 1; }
ip=$(python3 -c 'import ipaddress,sys;print(ipaddress.IPv4Address(sys.argv[1]))' "${1:?Укажите IPv4 сервера}")
apt-get update
apt-get install -y nginx python3 curl
install -d -m 755 /opt/sklad /var/www/sklad
install -m 644 index.html server.py /opt/sklad/
sed 's/<button id=network>/<button hidden id=network>/g' index.html > /var/www/sklad/index.html
chmod 644 /var/www/sklad/index.html
# Only traffic from the SSH tunnel reaches the application on loopback.
sed '/^Environment=SKLAD_TLS=/d' sklad.service > /etc/systemd/system/sklad.service
systemctl daemon-reload
systemctl enable sklad
systemctl restart sklad
curl --retry 6 --retry-connrefused --retry-delay 1 -fsS http://127.0.0.1:3010/ -o /dev/null
conf=/etc/nginx/conf.d/sklad-ip.conf
if [[ -e "$conf" ]] && ! grep -qx '# sklad-ip managed' "$conf"; then echo "$conf уже существует"; exit 1; fi
cat > "$conf" <<NGINX
# sklad-ip managed
server {
    listen 80;
    server_name $ip;
    root /var/www/sklad;
    index index.html;
    location = /api { return 403; }
    location / { try_files \$uri \$uri/ =404; }
}
NGINX
nginx -t
systemctl enable --now nginx
systemctl reload nginx
sleep 1
curl -fsS -H "Host: $ip" http://127.0.0.1/ | cmp - /var/www/sklad/index.html
echo "Игра установлена: http://$ip/ . Сетевой профиль доступен через SSH-туннель."
