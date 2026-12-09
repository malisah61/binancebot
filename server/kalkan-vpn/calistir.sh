#!/usr/bin/env bash
# ============================================================
#  Kalkan VPN — kripto-bot sunucusunda kurulum + saatlik sağlık kontrolü
#  systemd: kalkan-vpn.service / kalkan-vpn.timer (root olarak çalışır)
#
#  • Bot servislerine, bot koduna ve /etc/kripto.env'deki Binance anahtarlarına DOKUNMAZ.
#    /etc/kripto.env'den yalnızca TELEGRAM_TOKEN ve TELEGRAM_CHAT_ID satırları okunur.
#  • Sadece Xray (TCP 443) ve WireGuard (UDP 51820) ekler; Xray 1 çekirdek / 512 MB ile sınırlı.
#  • Kurulum bitince bağlantı linkini ve bot durumunu Telegram'a gönderir.
#  • Kurulum betiği: kur.sh (malisah61/vpn deposundaki sunucu/kur.sh'nin kopyası)
#
#  Kaldırmak için: units/kalkan-vpn.* dosyalarını silmek yeni kurulumu durdurur; sunucudan tamamen
#  temizlemek için: systemctl disable --now xray wg-quick@wg0 kalkan-vpn.timer
# ============================================================
set -uo pipefail
umask 077                                 # günlük ve link dosyaları sadece root'a açık

SURUM=1                                   # kur.sh değişirse artır → bir sonraki çalışmada yeniden kurulur
DIR="$(cd "$(dirname "$0")" && pwd)"
ISARET=/etc/kalkan/kurulum-surumu
HATA=/etc/kalkan/hata-sayisi
LOG=/var/log/kalkan-vpn.log
MAKS_DENEME=3

# Telegram: /etc/kripto.env içinden SADECE bu iki satır okunur
TG_TOKEN="$(grep -E '^TELEGRAM_TOKEN=' /etc/kripto.env 2>/dev/null | head -n1 | cut -d= -f2-)"
TG_CHAT="$(grep -E '^TELEGRAM_CHAT_ID=' /etc/kripto.env 2>/dev/null | head -n1 | cut -d= -f2-)"

tg() { # $1 = HTML biçimli metin
  [ -n "$TG_TOKEN" ] && [ -n "$TG_CHAT" ] || return 0
  curl -s --max-time 20 -X POST "https://api.telegram.org/bot${TG_TOKEN}/sendMessage" \
    --data-urlencode "chat_id=${TG_CHAT}" \
    --data-urlencode "parse_mode=HTML" \
    --data-urlencode "disable_web_page_preview=true" \
    --data-urlencode "text=$1" >/dev/null || true
}

html() { sed -e 's/\x1b\[[0-9;]*m//g' -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g'; }

bot_durumu() {
  local t
  for t in kripto-gercek.timer kripto-demo.timer kripto-guncelle.timer; do
    if systemctl is-active --quiet "$t"; then echo "✅ $t"; else echo "⚠️ $t çalışmıyor"; fi
  done
}

vpn_saglikli() { systemctl is-active --quiet xray && systemctl is-active --quiet wg-quick@wg0; }

mkdir -p /etc/kalkan && chmod 700 /etc/kalkan

# ---------------------------------------------------------- 1) Kurulu ise: sadece sağlık kontrolü
if [ "$(cat "$ISARET" 2>/dev/null)" = "$SURUM" ]; then
  if ! vpn_saglikli; then
    systemctl restart xray wg-quick@wg0 2>/dev/null
    sleep 5
    if vpn_saglikli; then
      tg "🛡️ Kalkan VPN durmuştu, yeniden başlatıldı ✅"
    else
      tg "⚠️ Kalkan VPN çalışmıyor, yeniden başlatılamadı. Bot bundan etkilenmez."
    fi
  fi
  exit 0
fi

# ---------------------------------------------------------- 2) Kurulum (en fazla MAKS_DENEME kez)
DENEME="$(cat "$HATA" 2>/dev/null || echo 0)"
if [ "$DENEME" -ge "$MAKS_DENEME" ]; then
  exit 0   # tekrar tekrar deneyip Telegram'ı doldurma; SURUM artırılınca yeniden denenir
fi

tg "🛡️ Kalkan VPN sunucuya kuruluyor (2–5 dk). Bot servislerine dokunulmuyor."

if KAYNAK_SINIRI=1 bash "$DIR/kur.sh" >"$LOG" 2>&1 && [ -s /etc/kalkan/link ] && vpn_saglikli; then
  echo "$SURUM" > "$ISARET"
  rm -f "$HATA"
  LINK="$(head -n1 /etc/kalkan/link)"
  tg "✅ <b>Kalkan VPN hazır!</b>

1) Aşağıdaki bağlantıya <b>dokun</b>, kopyalanır:

<code>${LINK}</code>

2) Kalkan VPN → <b>📋 Yapıştır</b> → <b>Ekle</b>
3) <b>⚡ Otomatik</b> → <b>BAĞLAN</b>
4) <b>🌍 Bağlantıyı test et</b> → Almanya görünmeli

Uygulamanın son sürümü: https://github.com/malisah61/vpn/releases/latest

⚠️ Bu bağlantı sunucunun anahtarıdır, kimseyle paylaşma.

<b>Bot durumu:</b>
$(bot_durumu)"
else
  echo $((DENEME + 1)) > "$HATA"
  SON="$(grep -vF -e '█' -e '▀' -e '▄' "$LOG" 2>/dev/null | tail -n 8 | html)"
  tg "❌ Kalkan VPN kurulamadı (deneme $((DENEME + 1))/$MAKS_DENEME). Bot bundan etkilenmedi.

<b>Bot durumu:</b>
$(bot_durumu)

Son satırlar:
<code>${SON}</code>"
  exit 1
fi
