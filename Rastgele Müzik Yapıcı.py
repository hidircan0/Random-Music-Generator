import tkinter as tk
import numpy as np
from scipy.io import wavfile
import random
import pygame

pygame.mixer.init()

def muzik_uret():
    nota_sayisi = int(nota_slider.get())
    nota_suresi = float(sure_slider.get())
    ornekleme_hizi = 44100
    
    dosya_adi = isim_girisi.get().strip()
    
    if not dosya_adi:
        dosya_adi = "benim_sarkim"
        
    if not dosya_adi.endswith(".wav"):
        dosya_adi += ".wav"
        
    ses_parcalari = []
    
    durum_etiketi.config(text="Üretiliyor... Lütfen bekleyin.", fg="blue")
    pencere.update()
    
    try:
        for i in range(nota_sayisi):
            rastgele_frekans = random.randint(200, 1000)
            t = np.linspace(0, nota_suresi, int(ornekleme_hizi * nota_suresi), endpoint=False)
            dalga = np.sin(2 * np.pi * rastgele_frekans * t)
            ses_parcalari.append(dalga)
            
        birlestirilmis_ses = np.concatenate(ses_parcalari)
        ses_verisi = np.int16(birlestirilmis_ses * 32767 * 0.5)
        
        wavfile.write(dosya_adi, ornekleme_hizi, ses_verisi)
        
        durum_etiketi.config(text=f"Başarılı! '{dosya_adi}' hazır.", fg="green")
        oynat_butonu.config(state=tk.NORMAL)
        oynat_butonu.dosya_adi = dosya_adi
        durdur_butonu.config(state=tk.NORMAL)
        
    except Exception as e:
        durum_etiketi.config(text="Bir hata oluştu!", fg="red")

def muzik_oynat():
    try:
        dosya = oynat_butonu.dosya_adi
        pygame.mixer.music.load(dosya)
        pygame.mixer.music.play()
        durum_etiketi.config(text=f"Şu an çalıyor: {dosya} 🎵", fg="purple")
    except Exception as e:
        durum_etiketi.config(text="Çalarken bir hata oluştu!", fg="red")

def muzik_durdur():
    try:
        pygame.mixer.music.stop()
        durum_etiketi.config(text="Müzik durduruldu ⏹️", fg="gray")
    except Exception as e:
        durum_etiketi.config(text="Durdururken bir hata oluştu!", fg="red")

pencere = tk.Tk()
pencere.title("Rastgele Müzik Üreticisi")
pencere.geometry("350x420")
pencere.resizable(False, False)

tk.Label(pencere, text="Şarkının Adı:", font=("Arial", 10, "bold")).pack(pady=(15, 5))
isim_girisi = tk.Entry(pencere, width=25, font=("Arial", 10))
isim_girisi.insert(0, "yeni_sarkim")
isim_girisi.pack()

tk.Label(pencere, text="Kaç Nota Üretilsin?", font=("Arial", 10, "bold")).pack(pady=(15, 0))
nota_slider = tk.Scale(pencere, from_=5, to=50, orient="horizontal", length=200)
nota_slider.set(15)
nota_slider.pack()

tk.Label(pencere, text="Her Bir Notanın Süresi (Saniye):", font=("Arial", 10, "bold")).pack(pady=(15, 0))
sure_slider = tk.Scale(pencere, from_=0.1, to=1.0, resolution=0.1, orient="horizontal", length=200)
sure_slider.set(0.3)
sure_slider.pack()

buton_cercevesi = tk.Frame(pencere)
buton_cercevesi.pack(pady=20)

uret_butonu = tk.Button(buton_cercevesi, text="Müzik Üret!", command=muzik_uret, bg="#4CAF50", fg="black", font=("Arial", 11, "bold"))
uret_butonu.grid(row=0, column=0, padx=10)

oynat_butonu = tk.Button(buton_cercevesi, text="Dinle 🎵", command=muzik_oynat, bg="#B9E007", fg="black", font=("Arial", 11, "bold"), state=tk.DISABLED)
oynat_butonu.grid(row=0, column=1, padx=10)

durdur_butonu = tk.Button(buton_cercevesi, text="Durdur ", command=muzik_durdur, bg="#B9E007", fg="black", font=("Arial", 11, "bold"), state=tk.DISABLED)
durdur_butonu.grid(row=0, column=2, padx=10)

durum_etiketi = tk.Label(pencere, text="", fg="gray", font=("Arial", 9, "bold"))
durum_etiketi.pack()

pencere.mainloop()