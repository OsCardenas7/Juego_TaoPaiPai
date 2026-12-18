# Animacion Tao Pai Pai

Juego arcade desarrollado en Python con Pygame. Controla a Tao Pai Pai y esquiva los pájaros durante el mayor tiempo posible hasta alcanzar 100 puntos.

## Requisitos

- Python 3.10 o superior
- Pygame
- Pillow

## Instalacion

1. Clona el repositorio:

   ```bash
   git clone https://github.com/OsCardenas7/Juego_TaoPaiPai.git
   cd Juego_TaoPaiPai
   ```

2. Crea y activa un entorno virtual:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Ejecuta el juego:

   ```bash
   python main.py
   ```

## Controles

| Tecla | Accion |
| --- | --- |
| Flechas | Mover a Tao Pai Pai |
| Espacio | Iniciar o reiniciar |
| P | Pausar o continuar |
| X | Salir |

## Estado del juego

- **Inicio:** muestra las instrucciones para comenzar.
- **Jugando:** el objetivo es esquivar pájaros y alcanzar 100 puntos.
- **Pausa:** detiene temporalmente la partida y la música.
- **Victoria:** aparece al llegar a 100 puntos.
- **Colision:** aparece al chocar con un pájaro.

## Estructura

```text
Animacion_TaoPaiPai/
├── main.py
├── requirements.txt
├── README.md
└── assets/
    ├── cielo.png
    ├── montanas.png
    ├── viento.png
    ├── tao.png
    ├── Parajo_1.gif
    └── Run.mp3
```

## Tecnologias

- [Python](https://www.python.org/)
- [Pygame](https://www.pygame.org/)
- [Pillow](https://python-pillow.org/)
