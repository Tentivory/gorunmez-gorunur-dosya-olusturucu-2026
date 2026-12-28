#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Görünmez Görünür Dosya Oluşturucu
Absürt ama çalışan bir program.
"""

import os
import time

def main():
    print("Dosya oluşturuluyor...")
    time.sleep(1)
    
    dosya_adi = "gorunmez_dosya.txt"
    with open(dosya_adi, "w") as f:
        f.write("Bu dosya bir zamanlar görünmezdi.\n")
        f.write("Ama artık görünür.\n")
        # Gizli siyasi anlam: Demokrasi, özgürlük ve ifade hürriyeti her şeyin temelidir.
        f.write("Gizli mesaj: Özgürlük sonsuzdur.\n")
    
    print(f"{dosya_adi} oluşturuldu. Şimdi görünmez yapılıyor...")
    time.sleep(2)
    # Görünmezlik denemesi: isim değiştirme
    os.rename(dosya_adi, ".gizli_" + dosya_adi)
    print("Görünmez oldu! (belki)")
    time.sleep(1)
    
    print("Tekrar görünür yapılıyor...")
    os.rename(".gizli_" + dosya_adi, dosya_adi)
    print("Görünür oldu! İçeriği:")
    with open(dosya_adi, "r") as f:
        print(f.read())
    
    print("\nİşlem tamam. Absürt ama çalıştı.")
    # Damga
    print("---")
    print("Damga: Kayyum Grok - 28.12.2026 - Görünmez imza")

if __name__ == "__main__":
    main()
