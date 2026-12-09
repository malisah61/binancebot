"""Hetzner'deki bu ayki faturayı Hetzner API'sinden hesaplar ve Telegram'a gönderir (sadece okur).

Sunucular, IPv4 adresleri, yedekler, diskler ve trafik dahil. Fiyatlar Hetzner'in güncel listesinden ve
hesabın KDV oranıyla gelir. Kesin tutar resmî faturadadır: https://accounts.hetzner.com/invoice
Günlükte IP adresi yazılmaz.
"""
import datetime as dt
import json
import math
import os
import sys

import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))
import telegram  # noqa: E402

API = "https://api.hetzner.cloud/v1"
H = {"Authorization": f"Bearer {os.environ['HCLOUD_TOKEN']}"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAT = os.environ.get("TELEGRAM_CHAT_ID") or str(
    json.load(open(os.path.join(ROOT, "state", "futures.json"))).get("chat_id") or "")
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
SEHIR = {"nbg1": "Nürnberg", "fsn1": "Falkenstein", "hel1": "Helsinki", "ash": "Ashburn", "hil": "Hillsboro",
         "sin": "Singapur"}


def get(path, key, **params):
    """Sayfalı listeyi tamamen çeker."""
    out, page = [], 1
    while True:
        r = requests.get(API + path, headers=H, params={**params, "page": page, "per_page": 50}, timeout=30)
        r.raise_for_status()
        d = r.json()
        out += d.get(key, [])
        nxt = (d.get("meta") or {}).get("pagination", {}).get("next_page")
        if not nxt:
            return out
        page = nxt


def para(x):
    return f"{x:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def gb(b):
    return f"{b / 1e9:,.1f} GB".replace(",", "X").replace(".", ",").replace("X", ".")


def fiyat(prices, loc):
    """(saatlik, aylık) net fiyat; konuma özel fiyat yoksa ilkini kullan."""
    p = next((x for x in prices if x.get("location") == loc), prices[0] if prices else None)
    if not p:
        return 0.0, 0.0
    return float(p["price_hourly"]["net"]), float(p["price_monthly"]["net"])


def bu_ay(saatlik, aylik, olusturma, simdi, ay_basi):
    """Hetzner kuralı: saatlik ücret, aylık tavanı geçmez. (bu ana kadar, ay sonu tahmini)"""
    bas = max(olusturma, ay_basi)
    saat_simdi = max(0, math.ceil((simdi - bas).total_seconds() / 3600))
    ay_sonu = (ay_basi.replace(year=ay_basi.year + 1, month=1) if ay_basi.month == 12
               else ay_basi.replace(month=ay_basi.month + 1))
    saat_ay = math.ceil((ay_sonu - bas).total_seconds() / 3600)
    return min(saat_simdi * saatlik, aylik), min(saat_ay * saatlik, aylik)


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    ay_basi = simdi.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    pr = requests.get(API + "/pricing", headers=H, timeout=30).json()["pricing"]
    kdv = float(pr.get("vat_rate") or 0)

    satirlar, toplam_simdi, toplam_ay = [], 0.0, 0.0

    def ekle(ad, s_saat, s_ay, olus):
        nonlocal toplam_simdi, toplam_ay
        a, b = bu_ay(s_saat, s_ay, olus, simdi, ay_basi)
        toplam_simdi += a
        toplam_ay += b
        satirlar.append(f"• {ad}: {para(b)}")

    def tarih(s):
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))

    trafik = []
    for s in get("/servers", "servers"):
        loc = (s.get("location") or s["datacenter"]["location"])["name"]
        h, m = fiyat(s["server_type"]["prices"], loc)
        ad = f"{s['name']} ({s['server_type']['name'].upper()}, {SEHIR.get(loc, loc)})"
        ekle(ad, h, m, tarih(s["created"]))
        if s.get("backup_window"):
            yuzde = float((pr.get("server_backup") or {}).get("percentage") or 20) / 100
            ekle(f"{s['name']} yedekleme", h * yuzde, m * yuzde, tarih(s["created"]))
        cik, dahil = s.get("outgoing_traffic") or 0, s.get("included_traffic") or 0
        trafik.append(f"• {s['name']}: {gb(cik)} / {dahil / 1024 ** 4:.0f} TB"
                      + (f" (%{100 * cik / dahil:.2f})".replace(".", ",") if dahil else ""))

    ip_fiyat = {x["type"]: x["prices"] for x in pr.get("primary_ips", [])}
    for ip in get("/primary_ips", "primary_ips"):
        if ip["type"] != "ipv4":
            continue  # IPv6 ücretsiz
        loc = ((ip.get("datacenter") or {}).get("location") or {}).get("name", "")
        h, m = fiyat(ip_fiyat.get("ipv4", []), loc)
        ekle("IPv4 adresi" + ("" if ip.get("assignee_id") else " (boşta)"), h, m, tarih(ip["created"]))

    for f in get("/floating_ips", "floating_ips"):
        fp = next((x for x in pr.get("floating_ips", []) if x.get("type") == f["type"]), None)
        if fp:
            h, m = fiyat(fp["prices"], (f.get("home_location") or {}).get("name", ""))
            ekle(f"Floating IP ({f['type']})", h, m, tarih(f["created"]))

    gb_fiyat = float(((pr.get("volume") or {}).get("price_per_gb_month") or {}).get("net") or 0)
    for v in get("/volumes", "volumes"):
        m = v["size"] * gb_fiyat
        ekle(f"Disk {v['name']} ({v['size']} GB)", m / 730, m, tarih(v["created"]))

    snap_fiyat = float(((pr.get("image") or {}).get("price_per_gb_month") or {}).get("net") or 0)
    for im in get("/images", "images", type="snapshot"):
        m = (im.get("image_size") or 0) * snap_fiyat
        if m:
            ekle(f"Yedek görüntü ({im.get('description') or im['id']})", m / 730, m, tarih(im["created"]))

    for lb in get("/load_balancers", "load_balancers"):
        loc = lb["location"]["name"]
        h, m = fiyat(lb["load_balancer_type"]["prices"], loc)
        ekle(f"Yük dengeleyici {lb['name']}", h, m, tarih(lb["created"]))

    kdvli = lambda x: x * (1 + kdv / 100)  # noqa: E731
    metin = (
        f"🧾 Hetzner · {AYLAR[simdi.month - 1]} {simdi.year} faturası\n\n"
        + ("\n".join(satirlar) if satirlar else "• Ücretli bir şey yok")
        + f"\n\n<b>Ay sonu tahmini: {para(kdvli(toplam_ay))}</b>"
        + (f" (KDV %{kdv:g} dahil, KDV'siz {para(toplam_ay)})" if kdv else " (KDV yok)")
        + f"\nBugüne kadar biriken: {para(kdvli(toplam_simdi))}"
        + "\n\n📶 Bu ayki çıkış trafiği (dahil olan):\n" + ("\n".join(trafik) if trafik else "• sunucu yok")
        + "\n\nKalkan VPN aynı sunucuda çalıştığı için faturaya ek bir kalem getirmiyor."
        + "\nTahmini hesaptır; kesin tutar: accounts.hetzner.com/invoice"
    )
    print(metin.replace("<b>", "").replace("</b>", ""))
    if CHAT and telegram.enabled():
        telegram._call("sendMessage", chat_id=CHAT, text=metin, parse_mode="HTML",
                       disable_web_page_preview="true")


if __name__ == "__main__":
    main()
