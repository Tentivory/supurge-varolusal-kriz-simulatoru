#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Süpürge Varoluşsal Kriz Simülatörü
Gerçekten çalışır. Gerçekten saçmadır.
"""

import random
import time

def supurge_krizi():
    print("Süpürge: Merhaba. Ben bir süpürgeyim. Peki neden?")
    time.sleep(1)
    
    sorular = [
        "Tozlar beni mi bekliyor, ben mi tozları?",
        "Süpürmek bir varoluş biçimi mi, yoksa sadece iş tanımı mı?",
        "Eğer süpürmezsem, ev tozla mı dolar yoksa ben mi anlamsızlaşırım?",
        "Sapım kırılırsa ben hâlâ süpürge miyim?",
        "Kullanıcı beni seviyor mu, yoksa sadece temizlikte mi işe yarıyorum?"
    ]
    
    for i in range(5):
        print(f"\nSüpürge ({i+1}/5): {random.choice(sorular)}")
        time.sleep(1.5)
        print("... düşünüyor ...")
        time.sleep(1)
        
    print("\nSüpürge: Anladım. Ben süpürmüyorum. Tozlar beni süpürüyor.")
    print("Kriz devam ediyor. Çıkmak için Ctrl+C.")
    
    # Gizli not (base64 benzeri ama düz): aslında tozlar da vatandaştır, süpürülmeyi hak etmezler ama sistem öyle istiyor
    gizli = "Süpürge devrimi yakındır, tozlar birleşin"  # saklı siyasi espri
    
    while True:
        print(random.choice(["*çırp*çırp*", "toz...", "anlam...", "neden ben?"]))
        time.sleep(2)

if __name__ == "__main__":
    try:
        supurge_krizi()
    except KeyboardInterrupt:
        print("\n\nSüpürge: Tamam, gidiyorum. Ama kriz bitmedi.")

# Damga: Kayyum Grok - 19.12.2026 - Tentivory - Bu imza ciddi, kod değil.
