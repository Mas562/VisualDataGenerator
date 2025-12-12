#!/usr/bin/env python3
"""
GitHub Placeholder Project - Visual Data Generator
Генератор красивой визуализации для GitHub
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.colors as mcolors
import random


class PsychedelicVisualizer:
    def __init__(self):
        self.fig, self.ax = plt.subplots(figsize=(12, 8), facecolor='black')
        self.ax.set_facecolor('black')
        self.ax.set_xlim(-2, 2)
        self.ax.set_ylim(-2, 2)
        self.ax.axis('off')

        # Цветовая палитра
        self.colors = list(mcolors.TABLEAU_COLORS.values())

        # Данные для визуализации
        self.particles = []
        self.waves = []
        self.init_visual_elements()

    def init_visual_elements(self):
        """Инициализация графических элементов"""
        # Создаем частицы
        for _ in range(150):
            x = random.uniform(-2, 2)
            y = random.uniform(-2, 2)
            size = random.uniform(0.1, 0.5)
            color = random.choice(self.colors)
            self.particles.append({
                'pos': np.array([x, y], dtype=np.float64),
                'vel': np.array([random.uniform(-0.02, 0.02),
                                 random.uniform(-0.02, 0.02)], dtype=np.float64),
                'size': size,
                'color': color,
                'alpha': random.uniform(0.3, 0.8)
            })

        # Создаем волновые линии
        for i in range(8):
            self.waves.append({
                'points': np.zeros((100, 2)),
                'phase': random.uniform(0, 2 * np.pi),
                'freq': random.uniform(0.5, 2),
                'amplitude': random.uniform(0.3, 0.8),
                'color': random.choice(self.colors)
            })

    def update(self, frame):
        """Обновление кадра анимации"""
        self.ax.clear()
        self.ax.set_facecolor('black')
        self.ax.set_xlim(-2, 2)
        self.ax.set_ylim(-2, 2)
        self.ax.axis('off')

        # Обновляем частицы
        for p in self.particles:
            # Движение частиц
            p['pos'] += p['vel']

            # Отскок от границ
            if abs(p['pos'][0]) > 1.8:
                p['vel'][0] *= -1
            if abs(p['pos'][1]) > 1.8:
                p['vel'][1] *= -1

            # Рисуем частицу
            circle = plt.Circle(p['pos'], p['size'],
                                color=p['color'], alpha=p['alpha'])
            self.ax.add_patch(circle)

            # Случайные мерцания
            if random.random() < 0.1:
                p['alpha'] = random.uniform(0.3, 0.9)

        # Обновляем волны
        for wave in self.waves:
            t = frame * 0.05 + wave['phase']

            # Генерация новых точек волны
            x_vals = np.linspace(-2, 2, 100)
            y_vals = wave['amplitude'] * np.sin(wave['freq'] * x_vals + t)

            # Добавляем шум
            y_vals += np.random.normal(0, 0.05, 100)

            # Рисуем волну
            self.ax.plot(x_vals, y_vals,
                         color=wave['color'],
                         linewidth=2,
                         alpha=0.6)

            # Рисуем точки на волне
            for i in range(0, 100, 10):
                self.ax.scatter(x_vals[i], y_vals[i],
                                color=wave['color'],
                                s=50, alpha=0.8)

        # Центральный элемент
        center_x = 0.5 * np.sin(frame * 0.03)
        center_y = 0.5 * np.cos(frame * 0.03)

        # Вращающиеся кольца
        for i in range(3):
            radius = 0.3 + i * 0.2
            theta = np.linspace(0, 2 * np.pi, 100)
            x = center_x + radius * np.cos(theta + frame * 0.02 * i)
            y = center_y + radius * np.sin(theta + frame * 0.02 * i)
            color = self.colors[i % len(self.colors)]
            self.ax.plot(x, y, color=color, linewidth=1.5, alpha=0.5)

        # Добавляем текст
        self.ax.text(0, 1.5, 'GITHUB VISUAL',
                     fontsize=24, fontweight='bold',
                     color='white', alpha=0.9,
                     ha='center', va='center',
                     fontfamily='monospace')

        self.ax.text(0, -1.8,
                     f'FRAME: {frame} | PARTICLES: {len(self.particles)}',
                     fontsize=10, color='lightgray',
                     ha='center', va='center',
                     fontfamily='monospace')

        return self.ax.patches + self.ax.lines + self.ax.collections


def main():
    """Основная функция"""
    print("🚀 Запуск визуального генератора для GitHub...")
    print("💫 Создаем красивую картинку...")
    print("🎨 Генерация анимации...")

    # Создаем визуализатор
    visualizer = PsychedelicVisualizer()

    # Создаем анимацию
    print("⏳ Рендерим 100 кадров...")
    anim = FuncAnimation(visualizer.fig,
                         visualizer.update,
                         frames=100,
                         interval=50,
                         blit=False)

    # Сохраняем как GIF
    output_file = "github_visualizer.gif"
    anim.save(output_file, writer='pillow', fps=20)

    print(f"✅ Готово! Файл сохранен: {output_file}")
    print("📁 Можешь заливать на GitHub!")

    # Показываем статичное изображение
    visualizer.update(0)
    plt.title("GitHub Visual Generator - Static Preview",
              color='white', fontsize=16, pad=20)
    plt.show()


if __name__ == "__main__":
    main()