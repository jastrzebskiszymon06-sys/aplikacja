%%writefile app.py
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# Ustawienia strony Streamlit
st.set_page_config(page_title="Święty Mikołaj 🎅", layout="centered")
st.title("Interaktywny Święty Mikołaj 🎅")

# Panel boczny (Sidebar) do interakcji
st.sidebar.header("Ustawienia Mikołaja")

# 1. Zmiana liczby prezentów
ocena = st.sidebar.slider("Wybierz ocenę (liczba prezentów)", min_value=1, max_value=10, value=5)
ilosc_prezentow = ocena

# 2. Zmiana koloru skóry
kolor_skory = st.sidebar.color_picker("Wybierz kolor skóry Mikołaja", "#ffcc99")

# 3. Zmiana grubości Mikołaja
grubosc_mikolaja = st.sidebar.slider("Grubość Mikołaja (szerokość ciała)", min_value=1.5, max_value=3.5, value=2.5, step=0.1)

# Pozostałe ustawienia (stałe lub predefiniowane)
kolor_stroju = st.sidebar.selectbox("Kolor stroju", ["red", "blue", "green", "purple"])
kolor_worka = st.sidebar.selectbox("Kolor worka", ["brown", "gold", "purple", "green"])

# Tworzenie wykresu Matplotlib
fig, ax = plt.subplots(figsize=(10, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')
ax.axis('off')
ax.set_facecolor('#10294d')
fig.patch.set_facecolor('#10294d')

# Gwiazdy
random.seed(42)  # Stały seed, aby gwiazdy i śnieg nie skakały przy każdym ruchu suwaka
for i in range(50):
    x = random.uniform(0, 10)
    y = random.uniform(5, 10)
    ax.scatter(x, y, color='gold', s=15)

# Płatki śniegu
for i in range(120):
    x = random.uniform(0, 10)
    y = random.uniform(0, 10)
    ax.scatter(x, y, color='white', s=random.randint(5, 25))

# Śnieg na ziemi
ax.add_patch(patches.Rectangle(
    (0, 0), 10, 1.2, color='white'
))

# Funkcja rysująca choinki
def choinka(x, y, skala):
    ax.add_patch(patches.Rectangle(
        (x-0.12*skala, y),
        0.24*skala, 0.6*skala,
        color='brown'
    ))
    for i in range(3):
        ax.add_patch(patches.Polygon([
            (x, y+(1.8-i*0.55)*skala),
            (x-0.7*skala+i*0.15*skala,
             y+(0.6-i*0.1)*skala),
            (x+0.7*skala-i*0.15*skala,
             y+(0.6-i*0.1)*skala)
        ], color='green'))
    ax.scatter(x, y+1.8*skala, color='gold', s=100*skala)

choinka(1.3, 1.1, 1.5)
choinka(8.8, 1.1, 1.4)

# Worek na prezenty
worek = patches.Ellipse(
    (7.3, 3), 2.3, 2.7,
    color=kolor_worka,
    ec='gold',
    linewidth=3
)
ax.add_patch(worek)

# Zawiązanie worka
ax.add_patch(patches.Ellipse(
    (7.3, 4.3), 1, 0.35,
    color=kolor_worka
))

# Prezenty w zależności od wyboru użytkownika
kolory_prezentow = ['red', 'blue', 'green', 'purple', 'orange', 'gold']
for i in range(ilosc_prezentow):
    x = 6.4 + (i % 3) * 0.65
    y = 4.35 + (i // 3) * 0.55

    ax.add_patch(patches.Rectangle(
        (x, y), 0.5, 0.55,
        color=kolory_prezentow[i % 6],
        ec='white',
        linewidth=1.5
    ))

    # Wstążka pionowa
    ax.plot([x+0.25, x+0.25], [y, y+0.55], color='gold', linewidth=3)
    # Wstążka pozioma
    ax.plot([x, x+0.5], [y+0.3, y+0.3], color='gold', linewidth=3)

# Ciało Mikołaja (szerokość zależna od parametru 'grubosc_mikolaja')
body = patches.Ellipse(
    (4.5, 3.1), grubosc_mikolaja, 3,
    color=kolor_stroju,
    ec='white',
    linewidth=2
)
ax.add_patch(body)

# Pas
pas_szerokosc = grubosc_mikolaja * 0.96
pas_x = 4.5 - (pas_szerokosc / 2)
ax.add_patch(patches.Rectangle(
    (pas_x, 2.8), pas_szerokosc, 0.35,
    color='black'
))

# Klamra
ax.add_patch(patches.Rectangle(
    (4.25, 2.75), 0.5, 0.45,
    color='gold', ec='black'
))

# Głowa i twarz (wykorzystuje wybrany kolor skóry)
ax.add_patch(patches.Circle(
    (4.5, 5.5), 1,
    color=kolor_skory
))

# Broda
ax.add_patch(patches.Polygon([
    (3.65, 5.3),
    (5.35, 5.3),
    (5.1, 4.4),
    (4.5, 3.9),
    (3.9, 4.4)
], color='white', ec='lightgray'))

# Wąsy
for x in [4.1, 4.9]:
    ax.add_patch(patches.Ellipse(
        (x, 5.25), 0.6, 0.25,
        color='white'
    ))

# Oczy
for x in [4.15, 4.85]:
    ax.add_patch(patches.Circle(
        (x, 5.8), 0.09, color='black'
    ))

# Nos
ax.add_patch(patches.Circle(
    (4.5, 5.4), 0.18, color='red'
))

# Czapka
ax.add_patch(patches.Polygon([
    (3.55, 6.1),
    (4.3, 7.6),
    (5.5, 6.1)
], color=kolor_stroju, ec='white', linewidth=2))

ax.add_patch(patches.Ellipse(
    (4.5, 6.1), 2, 0.35,
    color='white'
))

ax.add_patch(patches.Circle(
    (4.3, 7.65), 0.22,
    color='white'
))

# Ręce i rękawiczki
ax.plot([4.5 - (grubosc_mikolaja/2.5), 2.7], [3.8, 4.5], color=kolor_stroju, linewidth=18)
ax.plot([4.5 + (grubosc_mikolaja/2.5), 6.2], [3.8, 4.2], color=kolor_stroju, linewidth=18)

for x, y in [(2.7, 4.5), (6.2, 4.2)]:
    ax.add_patch(patches.Circle(
        (x, y), 0.25, color=kolor_skory
    ))

# Nogi i buty
for x in [4.5 - (grubosc_mikolaja/4), 4.5 + (grubosc_mikolaja/4)]:
    ax.plot([x, x], [1.8, 2.1], color='black', linewidth=15)

for x in [4.5 - (grubosc_mikolaja/3.1), 4.5 + (grubosc_mikolaja/3.1)]:
    ax.add_patch(patches.Ellipse(
        (x, 1.65), 0.8, 0.35,
        color='black'
    ))

# Napisy
ax.text(5, 9.2, 'WESOŁYCH ŚWIĄT!', fontsize=24, color='gold', ha='center', weight='bold')
ax.text(5, 8.7, 'Ho Ho Ho!', fontsize=18, color='white', ha='center')

ax.text(7.3, 1.3, f'Prezenty: {ilosc_prezentow}', fontsize=13, color='red', ha='center', weight='bold')
ax.text(5, 0.4, f'Twoja ocena: {ocena} - {ilosc_prezentow} prezentów!', fontsize=15, color='darkred', ha='center', weight='bold')

# Wyświetlenie wykresu w Streamlit
st.pyplot(fig)
