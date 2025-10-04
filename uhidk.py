import matplotlib.pyplot as plt
import numpy as np
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.core.image import Image as CoreImage
from io import BytesIO


class MatplotlibKivyApp(App):
    def build(self):
        # Membuat layout vertikal dengan padding dan spacing
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Membuat tombol untuk menampilkan grafik
        self.button = Button(text='Tampilkan Grafik', size_hint=(1, 0.2))
        self.button.bind(on_press=self.plot_graph)

        # Membuat widget Image untuk menampilkan grafik
        self.image = Image()

        # Menambahkan widget ke layout
        self.layout.add_widget(self.button)
        self.layout.add_widget(self.image)

        return self.layout

    def plot_graph(self, instance):
        # Membersihkan figure sebelumnya (penting!)
        plt.clf()
        
        # Membuat data contoh
        x = np.linspace(0, 10, 100)
        y = np.sin(x)

        # Membuat figure matplotlib
        fig = plt.figure(figsize=(5, 3))
        plt.plot(x, y, label='sin(x)', linewidth=2, color='blue')
        plt.title('Grafik sin(x)', fontsize=14, fontweight='bold')
        plt.xlabel('X', fontsize=10)
        plt.ylabel('sin(X)', fontsize=10)
        plt.grid(True, alpha=0.3, linestyle='--')
        plt.legend()
        plt.tight_layout()

        # Simpan plot ke BytesIO object
        buf = BytesIO()
        plt.savefig(buf, format='png', dpi=100)
        buf.seek(0)
        
        # Load gambar ke Kivy Image widget
        im = CoreImage(buf, ext='png')
        self.image.texture = im.texture
        
        # Tutup buffer dan figure
        buf.close()
        plt.close(fig)


if __name__ == '__main__':
    MatplotlibKivyApp().run()