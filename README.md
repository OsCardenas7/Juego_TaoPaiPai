# Juego Tao Pai Pai

Juego arcade desarrollado en Python con Pygame, basado en un proyecto compartido que fue modificado, ampliado y finalizado mediante mejoras en su funcionamiento y mecánicas.

El jugador controla a Tao Pai Pai y debe esquivar obstáculos durante el mayor tiempo posible hasta alcanzar 100 puntos.

## 🎮 Características

- Movimiento del personaje mediante el teclado.
- Obstáculos con aparición y posiciones aleatorias.
- Sistema de puntuación.
- Dificultad progresiva.
- Animación de personajes y elementos gráficos.
- Detección de colisiones mediante máscaras.
- Música de fondo.
- Pantalla de inicio.
- Sistema de pausa y reanudación.
- Condición de victoria al alcanzar 100 puntos.
- Reinicio de partidas.

## 🕹️ Controles

| Tecla | Acción |
|---|---|
| Flechas | Mover al personaje |
| Espacio | Iniciar o reiniciar |
| P | Pausar o continuar |
| X | Salir |

## 🛠️ Tecnologías utilizadas

- **Python:** lógica y funcionamiento del juego.
- **Pygame:** gráficos, eventos, animaciones, audio y mecánicas.
- **Pillow:** procesamiento y lectura de fotogramas GIF.

## 📋 Requisitos

- Python 3.10 o superior.
- Pygame.
- Pillow.

## 📦 Instalación

Clona el repositorio:

```bash
git clone https://github.com/OsCardenas7/Juego_TaoPaiPai.git
cd Juego_TaoPaiPai
```

Crea y activa un entorno virtual:

```bash
python -m venv .venv
```

En Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## ▶️ Ejecución

Inicia el juego:

```bash
python main.py
```

## 🏆 Objetivo

Esquiva los obstáculos, evita las colisiones y alcanza los 100 puntos para conseguir la victoria.

## 📁 Estructura del proyecto

```text
Juego_TaoPaiPai/
├── assets/
│   ├── cielo.png
│   ├── montanas.png
│   ├── viento.png
│   ├── tao.png
│   ├── Parajo_1.gif
│   └── Run.mp3
├── main.py
├── requirements.txt
└── README.md
```

## 👨‍💻 Participación en el proyecto

Proyecto basado en un desarrollo compartido, sobre el cual se realizaron modificaciones, mejoras y ajustes para completar y ampliar su funcionamiento.

## Autor

**Oscar Cárdenas**

Ingeniero de Sistemas | Especialista en Desarrollo de Software

- GitHub: https://github.com/OsCardenas7
- LinkedIn: https://www.linkedin.com/in/oscar-cardenas-aroca-a9a82522b/

---

Proyecto personal de práctica y aprendizaje en desarrollo de videojuegos con Python y Pygame.
